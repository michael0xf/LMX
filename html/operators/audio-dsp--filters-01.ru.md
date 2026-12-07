# Фильтры — 1

Фильтры — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

FIR-фильтр хранит коэффициенты и историю входных отсчётов. Расчёт прототипа подготавливает коэффициенты; обработка применяет их к потоку. Банк фильтров содержит несколько фаз или каналов, между которыми выбирает соответствующая операция.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L3835) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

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

- [`audio\dsp\bessel_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L28095)

  **Форма вызова [`bessel_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L28095):**

  ```lm2
  audio\dsp\liquid_dsp\bessel_azpkf(input__n input__z input__p input__k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3025](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3025)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e8591dda73442f93).

- [`audio\dsp\bilinear_nd`](../../docs/core_catalog/bindings/audio.lm2#L24994)

  вычислить билинейное z-преобразование, используя полиномиальное разложение в числителе и знаменателе

  **Форма вызова [`bilinear_nd`](../../docs/core_catalog/bindings/audio.lm2#L24994):**

  ```lm2
  audio\dsp\liquid_dsp\bilinear_nd(input__b input__b_order input__a input__a_order input__m input__bd input__ad)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3054](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3054) · [liquid.h:3074](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3074)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a1259b14442b0858).

- [`audio\dsp\bilinear_zpkf`](../../docs/core_catalog/bindings/audio.lm2#L24971)

  преобразовать аналоговую форму z/p/k в дискретную форму z/p/k (билинейное z-преобразование)

  **Форма вызова [`bilinear_zpkf`](../../docs/core_catalog/bindings/audio.lm2#L24971):**

  ```lm2
  audio\dsp\liquid_dsp\bilinear_zpkf(input__za input__nza input__pa input__npa input__ka input__m input__zd input__pd input__kd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3035](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3035) · [liquid.h:3044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3044)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_554dcec41d329119).

- [`audio\dsp\butter_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L28111)

  вычислять аналоговые нули, полюса, усиление для определенных type фильтров

  **Форма вызова [`butter_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L28111):**

  ```lm2
  audio\dsp\liquid_dsp\butter_azpkf(input__n input__za input__pa input__ka)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [butter.c:35](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/butter.c#L35) · [liquid.h:3004](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3004)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4f9f84af1e6789c1).

- [`audio\dsp\cheby1_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L27809)

  Вычислите аналоговые нули, полюса, усиление фильтра нижних частот Чебышева type I, группируя комплексно-сопряженные элементы вместе. Если порядок фильтра нечетный, единственный вещественный полюс находится в конце array. В аналоговом фильтре Чебышева I рода нули отсутствуют. _za : выходные аналоговые нули [длина: 0] _pa : выходные аналоговые полюса [длина: _n] _ka : выходное аналоговое усиление

  **Форма вызова [`cheby1_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L27809):**

  ```lm2
  audio\dsp\liquid_dsp\cheby1_azpkf(input__n input__ep input__z input__p input__k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cheby1.c:36](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/cheby1.c#L36) · [liquid.h:3009](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3009)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a10b9b53f1706679).

- [`audio\dsp\cheby2_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L27829)

  Вычислить аналоговые нули, полюса, усиление фильтра нижних частот Чебышева type II, группируя комплексно-сопряженные элементы вместе. Если порядок фильтра нечетный, единственный вещественный полюс находится в конце array. _ep : эпсилон, связанный с пульсациями в полосе задерживания _za : выходные аналоговые нули [длина: 2*floor(_n/2)] _pa : выходные аналоговые полюса [длина: _n] _ka : выходное аналоговое усиление

  **Форма вызова [`cheby2_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L27829):**

  ```lm2
  audio\dsp\liquid_dsp\cheby2_azpkf(input__n input__es input__z input__p input__k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cheby2.c:36](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/cheby2.c#L36) · [liquid.h:3014](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3014)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6a944c468b94ea0a).

- [`audio\dsp\ellip_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L27770)

  **Форма вызова [`ellip_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L27770):**

  ```lm2
  audio\dsp\liquid_dsp\ellip_azpkf(input__n input__ep input__es input__z input__p input__k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3019](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3019)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_78c9e821953c357d).

- [`audio\dsp\estimate_req_filter_As`](../../docs/core_catalog/bindings/audio.lm2#L22800)

  оценить заданное затухание в полосе задерживания фильтра

  **Форма вызова [`estimate_req_filter_As`](../../docs/core_catalog/bindings/audio.lm2#L22800):**

  ```lm2
  audio\dsp\liquid_dsp\estimate_req_filter_As(input__df input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [firdes.c:101](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdes.c#L101) · [liquid.h:2633](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2633)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_304773b099bbff06).

- [`audio\dsp\estimate_req_filter_df`](../../docs/core_catalog/bindings/audio.lm2#L22788)

  оценить пропускную способность перехода фильтра, заданную

  **Форма вызова [`estimate_req_filter_df`](../../docs/core_catalog/bindings/audio.lm2#L22788):**

  ```lm2
  audio\dsp\liquid_dsp\estimate_req_filter_df(input__as input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [firdes.c:141](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdes.c#L141) · [liquid.h:2639](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2639)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3817db546ee56c8a).

- [`audio\dsp\estimate_req_filter_len`](../../docs/core_catalog/bindings/audio.lm2#L11536)

  оценить требуемую длину фильтра с учетом

  **Форма вызова [`estimate_req_filter_len`](../../docs/core_catalog/bindings/audio.lm2#L11536):**

  ```lm2
  audio\dsp\liquid_dsp\estimate_req_filter_len(input__df input__as)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [firdes.c:72](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdes.c#L72) · [liquid.h:2627](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2627)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eb9be579328cbcb8).

- [`audio\dsp\fir_group_delay`](../../docs/core_catalog/bindings/audio.lm2#L26426)

  Вычислить групповую задержку для фильтра FIR

  **Форма вызова [`fir_group_delay`](../../docs/core_catalog/bindings/audio.lm2#L26426):**

  ```lm2
  audio\dsp\liquid_dsp\fir_group_delay(input__h input__n input__fc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [group_delay.c:30](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/group_delay.c#L30) · [liquid.h:2858](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2858)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1b43c664e25119e7).

- [`audio\dsp\firdespm_copy`](../../docs/core_catalog/bindings/audio.lm2#L5952)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`firdespm_copy`](../../docs/core_catalog/bindings/audio.lm2#L5952):**

  ```lm2
  audio\dsp\liquid_dsp\firdespm_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [firdespm.c:412](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdespm.c#L412) · [liquid.h:2741](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2741)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bb4dbade6409eccb).

- [`audio\dsp\firdespm_create`](../../docs/core_catalog/bindings/audio.lm2#L29192)

  создать object firdespm

  **Форма вызова [`firdespm_create`](../../docs/core_catalog/bindings/audio.lm2#L29192):**

  ```lm2
  audio\dsp\liquid_dsp\firdespm_create(input__h_len input__num_bands input__bands input__des input__weights input__wtype input__btype)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [firdespm.c:213](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdespm.c#L213) · [liquid.h:2711](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2711)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_96c41cbdcc9f0b4d).

- [`audio\dsp\firdespm_create_callback`](../../docs/core_catalog/bindings/audio.lm2#L29169)

  создать object firdespm с определяемым пользователем callback

  **Форма вызова [`firdespm_create_callback`](../../docs/core_catalog/bindings/audio.lm2#L29169):**

  ```lm2
  audio\dsp\liquid_dsp\firdespm_create_callback(input__h_len input__num_bands input__bands input__btype input__callback input__userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [firdespm.c:322](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdespm.c#L322) · [liquid.h:2727](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2727)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a3d0a2380c94daf5).

- [`audio\dsp\firdespm_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5962)

  уничтожить object firdespm

  **Форма вызова [`firdespm_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5962):**

  ```lm2
  audio\dsp\liquid_dsp\firdespm_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [firdespm.c:444](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdespm.c#L444) · [liquid.h:2744](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2744)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_71229ecd289604ad).

- [`audio\dsp\firdespm_execute`](../../docs/core_catalog/bindings/audio.lm2#L14881)

  выполнить проектирование фильтра, сохранив результат в _h

  **Форма вызова [`firdespm_execute`](../../docs/core_catalog/bindings/audio.lm2#L14881):**

  ```lm2
  audio\dsp\liquid_dsp\firdespm_execute(input__q input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [firdespm.c:500](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdespm.c#L500) · [liquid.h:2750](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2750)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_692dc3774c859e47).

- [`audio\dsp\firdespm_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L27722)

  выполнить проектирование фильтра для базового фильтра нижних частот

  **Форма вызова [`firdespm_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L27722):**

  ```lm2
  audio\dsp\liquid_dsp\firdespm_lowpass(input__n input__fc input__as input__mu input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [firdespm.c:162](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdespm.c#L162) · [liquid.h:2686](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2686)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7e1cc6403337e06f).

- [`audio\dsp\firdespm_print`](../../docs/core_catalog/bindings/audio.lm2#L5968)

  Распечатать внутренние данные object firdespm

  **Форма вызова [`firdespm_print`](../../docs/core_catalog/bindings/audio.lm2#L5968):**

  ```lm2
  audio\dsp\liquid_dsp\firdespm_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [firdespm.c:474](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdespm.c#L474) · [liquid.h:2747](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2747)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4d7c8b9860de0d24).

- [`audio\dsp\firdespm_run`](../../docs/core_catalog/bindings/audio.lm2#L29217)

  запустить проектирование фильтра (полный жизненный цикл object)

  **Форма вызова [`firdespm_run`](../../docs/core_catalog/bindings/audio.lm2#L29217):**

  ```lm2
  audio\dsp\liquid_dsp\firdespm_run(input__h_len input__num_bands input__bands input__des input__weights input__wtype input__btype input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [firdespm.c:133](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdespm.c#L133) · [liquid.h:2668](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2668)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5bda7d239b80cf19).

- [`audio\dsp\iir_group_delay`](../../docs/core_catalog/bindings/audio.lm2#L26738)

  Вычислить групповую задержку для фильтра IIR

  **Форма вызова [`iir_group_delay`](../../docs/core_catalog/bindings/audio.lm2#L26738):**

  ```lm2
  audio\dsp\liquid_dsp\iir_group_delay(input__b input__nb input__a input__na input__fc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [group_delay.c:58](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/group_delay.c#L58) · [liquid.h:2866](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2866)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_13ef2e1524925e2c).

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

- [`audio\dsp\firdecim_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5823)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`firdecim_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5823):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_cccf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4577) · [liquid.h:4641](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4641)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_97192eb7da135086).

- [`audio\dsp\firdecim_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L28162)

  Создайте дециматор из внешних коэффициентов

  **Форма вызова [`firdecim_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L28162):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_cccf_create(input__M input__h input__h_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4548](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4548) · [liquid.h:4641](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4641)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e9940a60898b3349).

- [`audio\dsp\firdecim_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L28564)

  Создайте дециматор из прототипа прототипа фильтра (окнная function Кайзера-Бесселя)

  **Форма вызова [`firdecim_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L28564):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_cccf_create_kaiser(input__M input__m input__as)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4556](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4556) · [liquid.h:4641](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4641)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9967a2d7665512dd).

- [`audio\dsp\firdecim_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L23043)

  Создать object дециматора из прототипа фильтра

  **Форма вызова [`firdecim_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L23043):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_cccf_create_prototype(input__type input__M input__m input__beta input__dt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4565](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4565) · [liquid.h:4641](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4641)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7dec186c7f75cbe4).

- [`audio\dsp\firdecim_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5833)

  Уничтожить object дециматора, освободив всю внутреннюю memory

  **Форма вызова [`firdecim_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5833):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_cccf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4580) · [liquid.h:4641](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4641)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b47ec788c0e4afe6).

- [`audio\dsp\firdecim_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14703)

  Выполнить дециматор на входных выборках _M

  **Форма вызова [`firdecim_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14703):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_cccf_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4613](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4613) · [liquid.h:4641](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4641)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f3f911a9ef66fc55).

- [`audio\dsp\firdecim_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14720)

  Выполнить дециматор на блоке входных выборок _n*_M

  **Форма вызова [`firdecim_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14720):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_cccf_execute_block(input__q input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4621](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4621) · [liquid.h:4641](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4641)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f860f3cddd4a5c0d).

- [`audio\dsp\firdecim_cccf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L14675)

  Вычислить комплексную частотную характеристику \(H\) дециматора на основе коэффициентов фильтра прототипа на определенной частоте \(f_c\)

  **Форма вызова [`firdecim_cccf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L14675):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_cccf_freqresp(input__q input__fc input__H)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4604](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4604) · [liquid.h:4641](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4641)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9ecdc271cdf86742).

- [`audio\dsp\firdecim_cccf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L5855)

  Получить скорость прореживания как целое значение

  **Форма вызова [`firdecim_cccf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L5855):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_cccf_get_decim_rate(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4589](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4589) · [liquid.h:4641](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4641)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_43a1f9bca8c567ee).

- [`audio\dsp\firdecim_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14688)

  Получить выходное масштабирование для дециматора

  **Форма вызова [`firdecim_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14688):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_cccf_get_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4598](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4598) · [liquid.h:4641](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4641)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_90d699eb4a2cfbc8).

- [`audio\dsp\firdecim_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5839)

  Распечатать свойства object дециматора на стандартный вывод

  **Форма вызова [`firdecim_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5839):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_cccf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4583](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4583) · [liquid.h:4641](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4641)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4ca4a5e038cc8085).

- [`audio\dsp\firdecim_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5845)

  Сбросить внутреннее состояние object дециматора

  **Форма вызова [`firdecim_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5845):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_cccf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4586](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4586) · [liquid.h:4641](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4641)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4461b9b06b8173b5).

- [`audio\dsp\firdecim_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14659)

  Установить выходное масштабирование для дециматора

  **Форма вызова [`firdecim_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14659):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_cccf_set_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4592](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4592) · [liquid.h:4641](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4641)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3d5afbe28d01f304).

- [`audio\dsp\firdecim_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5866)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`firdecim_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5866):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_crcf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4577) · [liquid.h:4636](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4636)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e846c940f557f308).

- [`audio\dsp\firdecim_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L28356)

  Создайте дециматор из внешних коэффициентов

  **Форма вызова [`firdecim_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L28356):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_crcf_create(input__M input__h input__h_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4548](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4548) · [liquid.h:4636](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4636)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4177991bc4a8fdff).

- [`audio\dsp\firdecim_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L28578)

  Создайте дециматор из прототипа прототипа фильтра (окнная function Кайзера-Бесселя)

  **Форма вызова [`firdecim_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L28578):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_crcf_create_kaiser(input__M input__m input__as)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4556](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4556) · [liquid.h:4636](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4636)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ce2be486104e0cd8).

- [`audio\dsp\firdecim_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L23061)

  Создать object дециматора из прототипа фильтра

  **Форма вызова [`firdecim_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L23061):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_crcf_create_prototype(input__type input__M input__m input__beta input__dt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4565](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4565) · [liquid.h:4636](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4636)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3e24172ee38357cb).

- [`audio\dsp\firdecim_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5876)

  Уничтожить object дециматора, освободив всю внутреннюю memory

  **Форма вызова [`firdecim_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5876):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_crcf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4580) · [liquid.h:4636](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4636)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_efd82ef042988b72).

- [`audio\dsp\firdecim_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14764)

  Выполнить дециматор на входных выборках _M

  **Форма вызова [`firdecim_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14764):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_crcf_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4613](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4613) · [liquid.h:4636](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4636)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8214ec16e602449d).

- [`audio\dsp\firdecim_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14781)

  Выполнить дециматор на блоке входных выборок _n*_M

  **Форма вызова [`firdecim_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14781):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_crcf_execute_block(input__q input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4621](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4621) · [liquid.h:4636](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4636)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_14bb40872ad0141e).

- [`audio\dsp\firdecim_crcf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L14749)

  Вычислить комплексную частотную характеристику \(H\) дециматора на основе коэффициентов фильтра прототипа на определенной частоте \(f_c\)

  **Форма вызова [`firdecim_crcf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L14749):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_crcf_freqresp(input__q input__fc input__H)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4604](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4604) · [liquid.h:4636](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4636)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9286f98adf6f5ab1).

- [`audio\dsp\firdecim_crcf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L5898)

  Получить скорость прореживания как целое значение

  **Форма вызова [`firdecim_crcf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L5898):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_crcf_get_decim_rate(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4589](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4589) · [liquid.h:4636](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4636)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_37d42b1b06fd4018).

- [`audio\dsp\firdecim_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14794)

  Получить выходное масштабирование для дециматора

  **Форма вызова [`firdecim_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14794):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_crcf_get_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4598](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4598) · [liquid.h:4636](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4636)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2d671f2fbae486f5).

- [`audio\dsp\firdecim_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5882)

  Распечатать свойства object дециматора на стандартный вывод

  **Форма вызова [`firdecim_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5882):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_crcf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4583](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4583) · [liquid.h:4636](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4636)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_10474ddbf702bace).

- [`audio\dsp\firdecim_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5888)

  Сбросить внутреннее состояние object дециматора

  **Форма вызова [`firdecim_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5888):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_crcf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4586](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4586) · [liquid.h:4636](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4636)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_713568c67c7ea037).

- [`audio\dsp\firdecim_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14733)

  Установить выходное масштабирование для дециматора

  **Форма вызова [`firdecim_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14733):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_crcf_set_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4592](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4592) · [liquid.h:4636](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4636)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a18a25c3b8748102).

- [`audio\dsp\firdecim_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5909)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`firdecim_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5909):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_rrrf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4577) · [liquid.h:4631](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4631)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_297dfe1aafb08a68).

- [`audio\dsp\firdecim_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L28370)

  Создайте дециматор из внешних коэффициентов

  **Форма вызова [`firdecim_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L28370):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_rrrf_create(input__M input__h input__h_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4548](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4548) · [liquid.h:4631](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4631)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a0b1d25d5b93c918).

- [`audio\dsp\firdecim_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L28592)

  Создайте дециматор из прототипа прототипа фильтра (окнная function Кайзера-Бесселя)

  **Форма вызова [`firdecim_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L28592):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_rrrf_create_kaiser(input__M input__m input__as)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4556](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4556) · [liquid.h:4631](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4631)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2b75c04380456813).

- [`audio\dsp\firdecim_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L23079)

  Создать object дециматора из прототипа фильтра

  **Форма вызова [`firdecim_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L23079):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_rrrf_create_prototype(input__type input__M input__m input__beta input__dt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4565](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4565) · [liquid.h:4631](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4631)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2772fb9056953d82).

- [`audio\dsp\firdecim_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5919)

  Уничтожить object дециматора, освободив всю внутреннюю memory

  **Форма вызова [`firdecim_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5919):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_rrrf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4580) · [liquid.h:4631](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4631)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_34bc7991a1537c45).

- [`audio\dsp\firdecim_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14851)

  Выполнить дециматор на входных выборках _M

  **Форма вызова [`firdecim_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14851):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_rrrf_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4613](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4613) · [liquid.h:4631](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4631)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f2f31dbcaece6ff6).

- [`audio\dsp\firdecim_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14868)

  Выполнить дециматор на блоке входных выборок _n*_M

  **Форма вызова [`firdecim_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14868):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4621](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4621) · [liquid.h:4631](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4631)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ef92ff90a27310c8).

- [`audio\dsp\firdecim_rrrf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L14823)

  Вычислить комплексную частотную характеристику \(H\) дециматора на основе коэффициентов фильтра прототипа на определенной частоте \(f_c\)

  **Форма вызова [`firdecim_rrrf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L14823):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_rrrf_freqresp(input__q input__fc input__H)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4604](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4604) · [liquid.h:4631](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4631)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_76e066e51c2d43d1).

- [`audio\dsp\firdecim_rrrf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L5941)

  Получить скорость прореживания как целое значение

  **Форма вызова [`firdecim_rrrf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L5941):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_rrrf_get_decim_rate(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4589](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4589) · [liquid.h:4631](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4631)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d25f849dc60c77fd).

- [`audio\dsp\firdecim_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14836)

  Получить выходное масштабирование для дециматора

  **Форма вызова [`firdecim_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14836):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_rrrf_get_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4598](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4598) · [liquid.h:4631](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4631)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0af6cd4de998e774).

- [`audio\dsp\firdecim_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5925)

  Распечатать свойства object дециматора на стандартный вывод

  **Форма вызова [`firdecim_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5925):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_rrrf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4583](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4583) · [liquid.h:4631](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4631)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_74e0a2222639851c).

- [`audio\dsp\firdecim_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5931)

  Сбросить внутреннее состояние object дециматора

  **Форма вызова [`firdecim_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5931):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_rrrf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4586](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4586) · [liquid.h:4631](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4631)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_22f24c5d27cda00c).

- [`audio\dsp\firdecim_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14807)

  Установить выходное масштабирование для дециматора

  **Форма вызова [`firdecim_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14807):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_rrrf_set_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4592](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4592) · [liquid.h:4631](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4631)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0a7a824cbe05b0b2).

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

- [`audio\dsp\firfarrow_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L28811)

  Создать object фирфарроу

  **Форма вызова [`firfarrow_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L28811):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_crcf_create(input__h_len input__p input__fc input__as)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5577) · [liquid.h:5654](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5654)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_40fd05c9b107e1bc).

- [`audio\dsp\firfarrow_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5979)

  Уничтожить object «Фирфарроу», освободив всю внутреннюю memory.

  **Форма вызова [`firfarrow_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5979):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_crcf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5587](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5587) · [liquid.h:5654](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5654)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1a185fcc85b41d74).

- [`audio\dsp\firfarrow_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14947)

  Выполнить внутреннее скалярное произведение firfarrow

  **Форма вызова [`firfarrow_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14947):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_crcf_execute(input__q input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5608](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5608) · [liquid.h:5654](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5654)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9118b9742d0c4075).

- [`audio\dsp\firfarrow_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14965)

  Выполните фильтр Фиферроу на блоке образцов. Разрешена операция на месте (входной и выходной array могут использовать один и тот же pointer)

  **Форма вызова [`firfarrow_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14965):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_crcf_execute_block(input__q input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5614](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5614) · [liquid.h:5654](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5654)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c493b32c0fa29cca).

- [`audio\dsp\firfarrow_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L14934)

  Вычислить сложную частотную характеристику

  **Форма вызова [`firfarrow_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L14934):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_crcf_freqresponse(input__q input__fc input__H)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5635](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5635) · [liquid.h:5654](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5654)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_20aa101e86a97045).

- [`audio\dsp\firfarrow_crcf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L14978)

  Получить коэффициенты object фирфарроу

  **Форма вызова [`firfarrow_crcf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L14978):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_crcf_get_coefficients(input__q input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5629](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5629) · [liquid.h:5654](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5654)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5f99ef030804472b).

- [`audio\dsp\firfarrow_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6001)

  Получить длину object firfarrow (количество нажатий фильтра)

  **Форма вызова [`firfarrow_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6001):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_crcf_get_length(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5626](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5626) · [liquid.h:5654](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5654)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_06e7e7ad7b47f866).

- [`audio\dsp\firfarrow_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L14907)

  Вычислить групповую задержку [примеры]

  **Форма вызова [`firfarrow_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L14907):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_crcf_groupdelay(input__q input__fc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5643](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5643) · [liquid.h:5654](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5654)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_881142def6c406c1).

- [`audio\dsp\firfarrow_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5985)

  Распечатать внутренние свойства object firfarrow

  **Форма вызова [`firfarrow_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5985):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_crcf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5590](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5590) · [liquid.h:5654](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5654)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1fe7fd42e3c0cb74).

- [`audio\dsp\firfarrow_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L14894)

  Вставьте образец в object Firfarrow

  **Форма вызова [`firfarrow_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L14894):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_crcf_push(input__q input__x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5596](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5596) · [liquid.h:5654](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5654)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0d7c1e3d4dafb262).

- [`audio\dsp\firfarrow_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5991)

  Сбросить внутреннее состояние object Firfarrow

  **Форма вызова [`firfarrow_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5991):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_crcf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5593](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5593) · [liquid.h:5654](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5654)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_161da36bc7d024c1).

- [`audio\dsp\firfarrow_crcf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L14919)

  Установить дробную задержку object Firfarrow

  **Форма вызова [`firfarrow_crcf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L14919):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_crcf_set_delay(input__q input__mu)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5602](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5602) · [liquid.h:5654](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5654)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ce3c39662a3f58b1).

- [`audio\dsp\firfarrow_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L28827)

  Создать object фирфарроу

  **Форма вызова [`firfarrow_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L28827):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_rrrf_create(input__h_len input__p input__fc input__as)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5577) · [liquid.h:5649](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5649)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d454e46b51fe69b4).

- [`audio\dsp\firfarrow_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6012)

  Уничтожить object «Фирфарроу», освободив всю внутреннюю memory.

  **Форма вызова [`firfarrow_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6012):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_rrrf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5587](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5587) · [liquid.h:5649](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5649)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b16b2a69117f608d).

- [`audio\dsp\firfarrow_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15055)

  Выполнить внутреннее скалярное произведение firfarrow

  **Форма вызова [`firfarrow_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15055):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_rrrf_execute(input__q input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5608](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5608) · [liquid.h:5649](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5649)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e0363c6e1c6adf66).

- [`audio\dsp\firfarrow_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15073)

  Выполните фильтр Фиферроу на блоке образцов. Разрешена операция на месте (входной и выходной array могут использовать один и тот же pointer)

  **Форма вызова [`firfarrow_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15073):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5614](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5614) · [liquid.h:5649](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5649)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_70d130e2bf0ac8b2).

- [`audio\dsp\firfarrow_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L15030)

  Вычислить сложную частотную характеристику

  **Форма вызова [`firfarrow_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L15030):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_rrrf_freqresponse(input__q input__fc input__H)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5635](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5635) · [liquid.h:5649](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5649)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9ce0ff782b64bd20).

- [`audio\dsp\firfarrow_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L15043)

  Получить коэффициенты object фирфарроу

  **Форма вызова [`firfarrow_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L15043):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_rrrf_get_coefficients(input__q input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5629](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5629) · [liquid.h:5649](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5649)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4a1447c01743b919).

- [`audio\dsp\firfarrow_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6034)

  Получить длину object firfarrow (количество нажатий фильтра)

  **Форма вызова [`firfarrow_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6034):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_rrrf_get_length(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5626](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5626) · [liquid.h:5649](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5649)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_18f23f881e55c1b2).

- [`audio\dsp\firfarrow_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L14991)

  Вычислить групповую задержку [примеры]

  **Форма вызова [`firfarrow_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L14991):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_rrrf_groupdelay(input__q input__fc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5643](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5643) · [liquid.h:5649](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5649)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3d465a0d42a69c55).

- [`audio\dsp\firfarrow_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6018)

  Распечатать внутренние свойства object firfarrow

  **Форма вызова [`firfarrow_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6018):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_rrrf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5590](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5590) · [liquid.h:5649](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5649)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_268069eef4074e88).

- [`audio\dsp\firfarrow_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L15015)

  Вставьте образец в object Firfarrow

  **Форма вызова [`firfarrow_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L15015):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_rrrf_push(input__q input__x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5596](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5596) · [liquid.h:5649](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5649)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5947fe4cb83ee011).

- [`audio\dsp\firfarrow_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6024)

  Сбросить внутреннее состояние object Firfarrow

  **Форма вызова [`firfarrow_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6024):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_rrrf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5593](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5593) · [liquid.h:5649](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5649)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a093c02b8ad92baa).

- [`audio\dsp\firfarrow_rrrf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L15003)

  Установить дробную задержку object Firfarrow

  **Форма вызова [`firfarrow_rrrf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L15003):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_rrrf_set_delay(input__q input__mu)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5602](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5602) · [liquid.h:5649](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5649)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5442d1544b335984).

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

- [`audio\dsp\firfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6045)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`firfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6045):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3373](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3373) · [liquid.h:3473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3473)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2da418915838fa54).

- [`audio\dsp\firfilt_cccf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L15154)

  Копирование внутренних коэффициентов во внешний buffer

  **Форма вызова [`firfilt_cccf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L15154):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_copy_coefficients(input__q input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3443](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3443) · [liquid.h:3473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3473)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fd85be77cc1dd605).

- [`audio\dsp\firfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L24569)

  Создайте object фильтра с конечной импульсной характеристикой (firfilt), напрямую задав коэффициенты фильтра в array.

  **Форма вызова [`firfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L24569):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_create(input__h input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3305](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3305) · [liquid.h:3473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3473)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ff181bf5d8488428).

- [`audio\dsp\firfilt_cccf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L27366)

  Создайте блокирующий фильтр DC из прототипа.

  **Форма вызова [`firfilt_cccf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L27366):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_create_dc_blocker(input__m input__as)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3349](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3349) · [liquid.h:3473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3473)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_65361c256fd84a8a).

- [`audio\dsp\firfilt_cccf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L27479)

  Создайте object из прототипа алгоритма Паркса-Макклеллана.

  **Форма вызова [`firfilt_cccf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L27479):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_create_firdespm(input__h_len input__fc input__as)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3336](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3336) · [liquid.h:3473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3473)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a11fefe94eeec204).

- [`audio\dsp\firfilt_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27655)

  Создайте object, используя оконный method sinc Кайзера-Бесселя.

  **Форма вызова [`firfilt_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27655):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_create_kaiser(input__n input__fc input__as input__mu)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3312](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3312) · [liquid.h:3473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3473)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bf7fe847cef79710).

- [`audio\dsp\firfilt_cccf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L27521)

  Создать режекторный фильтр из прототипа

  **Форма вызова [`firfilt_cccf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L27521):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_create_notch(input__m input__as input__f0)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3355](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3355) · [liquid.h:3473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3473)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f0eebb01da1c9dd5).

- [`audio\dsp\firfilt_cccf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L30363)

  Создать прототип прямоугольного фильтра; то есть \( \vec{h} = \{ 1, 1, 1, \ldots 1 \} \)

  **Форма вызова [`firfilt_cccf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L30363):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_create_rect(input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3344](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3344) · [liquid.h:3473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3473)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b4d95f29ee17cbbb).

- [`audio\dsp\firfilt_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L23192)

  Создайте object на основе прототипа Найквиста с квадратным корнем. Длина фильтра будет равна \(2 k m + 1 \) выборок с задержкой \( k m + 1 \) выборок.

  **Форма вызова [`firfilt_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L23192):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_create_rnyquist(input__type input__k input__m input__beta input__mu)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3322](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3322) · [liquid.h:3473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3473)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_24e55ad0d0a433cb).

- [`audio\dsp\firfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6065)

  Уничтожить object фильтра и освободить всю внутреннюю memory.

  **Форма вызова [`firfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6065):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3376](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3376) · [liquid.h:3473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3473)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0c234e4b53887a73).

- [`audio\dsp\firfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15178)

  Выполнить векторное скалярное произведение внутреннего buffer и коэффициентов фильтра.

  **Форма вызова [`firfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15178):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_execute(input__q input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3411](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3411) · [liquid.h:3473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3473)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c1f6dc8bae898c91).

- [`audio\dsp\firfilt_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15226)

  Выполнить фильтр на блоке входных выборок; разрешена операция на месте (_x и _y могут указывать на одно и то же место в memory)

  **Форма вызова [`firfilt_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15226):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_execute_block(input__q input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3426](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3426) · [liquid.h:3473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3473)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e840c319d8316739).

- [`audio\dsp\firfilt_cccf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L15113)

  Выполнить фильтр по одной выборке, что эквивалентно push() и Execute().

  **Форма вызова [`firfilt_cccf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L15113):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_execute_one(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3418](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3418) · [liquid.h:3473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3473)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0391e2c12e86940e).

- [`audio\dsp\firfilt_cccf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L15141)

  Вычислите комплексную частотную характеристику object фильтра

  **Форма вызова [`firfilt_cccf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L15141):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_freqresponse(input__q input__fc input__H)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3449](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3449) · [liquid.h:3473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3473)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2e60f59b6fc89bf8).

- [`audio\dsp\firfilt_cccf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L6055)

  Получить pointer на array коэффициентов

  **Форма вызова [`firfilt_cccf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L6055):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_get_coefficients(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3440](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3440) · [liquid.h:3473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3473)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4ab598981a6fb9d9).

- [`audio\dsp\firfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6087)

  Получить длину object фильтра (количество внутренних коэффициентов)

  **Форма вызова [`firfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6087):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_get_length(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3437](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3437) · [liquid.h:3473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3473)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_406a3d31a2fed39b).

- [`audio\dsp\firfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15166)

  Получите выходное масштабирование для фильтра

  **Форма вызова [`firfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15166):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_get_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3391](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3391) · [liquid.h:3473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3473)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1061ad668a4548e4).

- [`audio\dsp\firfilt_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15126)

  Вычислить и вернуть групповую задержку object фильтра

  **Форма вызова [`firfilt_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15126):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_groupdelay(input__q input__fc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3457](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3457) · [liquid.h:3473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3473)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_518bc69e261d81ba).

- [`audio\dsp\firfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6071)

  Вывести информацию об object фильтра на стандартный вывод

  **Форма вызова [`firfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6071):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3382](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3382) · [liquid.h:3473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3473)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e1e2df25b9fd499f).

- [`audio\dsp\firfilt_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L15098)

  Поместите образец во внутренний buffer object фильтра.

  **Форма вызова [`firfilt_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L15098):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_push(input__q input__x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3397](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3397) · [liquid.h:3473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3473)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_75bf5fffd2fbd93e).

- [`audio\dsp\firfilt_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L15194)

  Воссоздайте object фильтра потенциально другой длины с другими коэффициентами. Если длина фильтра не изменяется, перераспределение memory не выполняется.

  **Форма вызова [`firfilt_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L15194):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_recreate(input__q input__h input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3363](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3363) · [liquid.h:3473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3473)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_92090f3d92762943).

- [`audio\dsp\firfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6077)

  Сбросить внутренний buffer object фильтра

  **Форма вызова [`firfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6077):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3379](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3379) · [liquid.h:3473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3473)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_646ae38a063ad8e3).

- [`audio\dsp\firfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L15086)

  Установите выходное масштабирование для фильтра

  **Форма вызова [`firfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L15086):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_set_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3385](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3385) · [liquid.h:3473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3473)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_30f5d9294278c7b2).

- [`audio\dsp\firfilt_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L15208)

  Записать блок выборок во внутренний buffer object фильтра.

  **Форма вызова [`firfilt_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L15208):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_write(input__q input__x input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3403](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3403) · [liquid.h:3473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3473)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_21894b6b14f8b9f6).

- [`audio\dsp\firfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6098)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`firfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6098):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3373](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3373) · [liquid.h:3468](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3468)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f003102556828db6).

- [`audio\dsp\firfilt_crcf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L15353)

  Копирование внутренних коэффициентов во внешний buffer

  **Форма вызова [`firfilt_crcf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L15353):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_copy_coefficients(input__q input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3443](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3443) · [liquid.h:3468](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3468)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9952daa5ec852319).

- [`audio\dsp\firfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26306)

  Создайте object фильтра с конечной импульсной характеристикой (firfilt), напрямую задав коэффициенты фильтра в array.

  **Форма вызова [`firfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26306):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_create(input__h input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3305](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3305) · [liquid.h:3468](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3468)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e25883dda930b068).

- [`audio\dsp\firfilt_crcf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L27378)

  Создайте блокирующий фильтр DC из прототипа.

  **Форма вызова [`firfilt_crcf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L27378):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_create_dc_blocker(input__m input__as)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3349](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3349) · [liquid.h:3468](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3468)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8bae86e3160a5c3d).

- [`audio\dsp\firfilt_crcf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L27493)

  Создайте object из прототипа алгоритма Паркса-Макклеллана.

  **Форма вызова [`firfilt_crcf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L27493):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_create_firdespm(input__h_len input__fc input__as)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3336](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3336) · [liquid.h:3468](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3468)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d9aa76f3d96a233a).

- [`audio\dsp\firfilt_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27671)

  Создайте object, используя оконный method sinc Кайзера-Бесселя.

  **Форма вызова [`firfilt_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27671):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_create_kaiser(input__n input__fc input__as input__mu)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3312](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3312) · [liquid.h:3468](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3468)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a7bb27cdb5509faa).

- [`audio\dsp\firfilt_crcf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L27535)

  Создать режекторный фильтр из прототипа

  **Форма вызова [`firfilt_crcf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L27535):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_create_notch(input__m input__as input__f0)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3355](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3355) · [liquid.h:3468](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3468)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9e83546470d374f1).

- [`audio\dsp\firfilt_crcf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L30373)

  Создать прототип прямоугольного фильтра; то есть \( \vec{h} = \{ 1, 1, 1, \ldots 1 \} \)

  **Форма вызова [`firfilt_crcf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L30373):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_create_rect(input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3344](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3344) · [liquid.h:3468](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3468)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ae87c57234ee91b5).

- [`audio\dsp\firfilt_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L23211)

  Создайте object на основе прототипа Найквиста с квадратным корнем. Длина фильтра будет равна \(2 k m + 1 \) выборок с задержкой \( k m + 1 \) выборок.

  **Форма вызова [`firfilt_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L23211):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_create_rnyquist(input__type input__k input__m input__beta input__mu)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3322](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3322) · [liquid.h:3468](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3468)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_abcb71cb845ccf26).

- [`audio\dsp\firfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6118)

  Уничтожить object фильтра и освободить всю внутреннюю memory.

  **Форма вызова [`firfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6118):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3376](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3376) · [liquid.h:3468](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3468)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d4b89a6e9b752fb2).

- [`audio\dsp\firfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15307)

  Выполнить векторное скалярное произведение внутреннего buffer и коэффициентов фильтра.

  **Форма вызова [`firfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15307):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_execute(input__q input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3411](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3411) · [liquid.h:3468](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3468)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_31f1f37736bf1f6e).

- [`audio\dsp\firfilt_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15340)

  Выполнить фильтр на блоке входных выборок; разрешена операция на месте (_x и _y могут указывать на одно и то же место в memory)

  **Форма вызова [`firfilt_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15340):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_execute_block(input__q input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3426](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3426) · [liquid.h:3468](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3468)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f8af1a36a435b6af).

- [`audio\dsp\firfilt_crcf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L15254)

  Выполнить фильтр по одной выборке, что эквивалентно push() и Execute().

  **Форма вызова [`firfilt_crcf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L15254):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_execute_one(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3418](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3418) · [liquid.h:3468](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3468)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1deb7920e29ae084).

- [`audio\dsp\firfilt_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L15294)

  Вычислите комплексную частотную характеристику object фильтра

  **Форма вызова [`firfilt_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L15294):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_freqresponse(input__q input__fc input__H)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3449](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3449) · [liquid.h:3468](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3468)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e705ea77b46756e4).

- [`audio\dsp\firfilt_crcf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L6108)

  Получить pointer на array коэффициентов

  **Форма вызова [`firfilt_crcf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L6108):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_get_coefficients(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3440](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3440) · [liquid.h:3468](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3468)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1ca6e867ed96a5e5).

- [`audio\dsp\firfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6140)

  Получить длину object фильтра (количество внутренних коэффициентов)

  **Форма вызова [`firfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6140):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_get_length(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3437](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3437) · [liquid.h:3468](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3468)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6969a3709afef45f).

- [`audio\dsp\firfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15365)

  Получите выходное масштабирование для фильтра

  **Форма вызова [`firfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15365):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_get_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3391](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3391) · [liquid.h:3468](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3468)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6b81b7b5ad8a15da).

- [`audio\dsp\firfilt_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15267)

  Вычислить и вернуть групповую задержку object фильтра

  **Форма вызова [`firfilt_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15267):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_groupdelay(input__q input__fc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3457](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3457) · [liquid.h:3468](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3468)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5f680e9d9232a6da).

- [`audio\dsp\firfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6124)

  Вывести информацию об object фильтра на стандартный вывод

  **Форма вызова [`firfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6124):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3382](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3382) · [liquid.h:3468](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3468)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d5c78b4d87f06e44).

- [`audio\dsp\firfilt_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L15239)

  Поместите образец во внутренний buffer object фильтра.

  **Форма вызова [`firfilt_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L15239):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_push(input__q input__x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3397](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3397) · [liquid.h:3468](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3468)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_54da3da42d22b1c2).

- [`audio\dsp\firfilt_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L15381)

  Воссоздайте object фильтра потенциально другой длины с другими коэффициентами. Если длина фильтра не изменяется, перераспределение memory не выполняется.

  **Форма вызова [`firfilt_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L15381):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_recreate(input__q input__h input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3363](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3363) · [liquid.h:3468](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3468)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6c273045bd2362a6).

- [`audio\dsp\firfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6130)

  Сбросить внутренний buffer object фильтра

  **Форма вызова [`firfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6130):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3379](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3379) · [liquid.h:3468](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3468)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f99497e310d1372b).

- [`audio\dsp\firfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L15279)

  Установите выходное масштабирование для фильтра

  **Форма вызова [`firfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L15279):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_set_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3385](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3385) · [liquid.h:3468](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3468)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a77e8071899e0edb).

- [`audio\dsp\firfilt_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L15322)

  Записать блок выборок во внутренний buffer object фильтра.

  **Форма вызова [`firfilt_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L15322):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_write(input__q input__x input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3403](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3403) · [liquid.h:3468](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3468)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ed947e657e30d5fd).

- [`audio\dsp\firfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6151)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`firfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6151):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3373](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3373) · [liquid.h:3463](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3463)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_62f0e846efce7d40).

- [`audio\dsp\firfilt_rrrf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L15461)

  Копирование внутренних коэффициентов во внешний buffer

  **Форма вызова [`firfilt_rrrf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L15461):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_copy_coefficients(input__q input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3443](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3443) · [liquid.h:3463](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3463)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a0f48a7ee31fa9e0).

- [`audio\dsp\firfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26319)

  Создайте object фильтра с конечной импульсной характеристикой (firfilt), напрямую задав коэффициенты фильтра в array.

  **Форма вызова [`firfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26319):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_create(input__h input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3305](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3305) · [liquid.h:3463](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3463)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_79e3273d25fb9595).

- [`audio\dsp\firfilt_rrrf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L27390)

  Создайте блокирующий фильтр DC из прототипа.

  **Форма вызова [`firfilt_rrrf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L27390):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_create_dc_blocker(input__m input__as)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3349](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3349) · [liquid.h:3463](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3463)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6c4bde4e57ed8872).

- [`audio\dsp\firfilt_rrrf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L27507)

  Создайте object из прототипа алгоритма Паркса-Макклеллана.

  **Форма вызова [`firfilt_rrrf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L27507):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_create_firdespm(input__h_len input__fc input__as)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3336](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3336) · [liquid.h:3463](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3463)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_29188dff2e06c2ea).

- [`audio\dsp\firfilt_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27687)

  Создайте object, используя оконный method sinc Кайзера-Бесселя.

  **Форма вызова [`firfilt_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27687):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_create_kaiser(input__n input__fc input__as input__mu)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3312](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3312) · [liquid.h:3463](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3463)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_55e43ed222a5fc0a).

- [`audio\dsp\firfilt_rrrf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L27549)

  Создать режекторный фильтр из прототипа

  **Форма вызова [`firfilt_rrrf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L27549):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_create_notch(input__m input__as input__f0)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3355](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3355) · [liquid.h:3463](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3463)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bd56c51ea8f6a13a).

- [`audio\dsp\firfilt_rrrf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L30383)

  Создать прототип прямоугольного фильтра; то есть \( \vec{h} = \{ 1, 1, 1, \ldots 1 \} \)

  **Форма вызова [`firfilt_rrrf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L30383):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_create_rect(input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3344](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3344) · [liquid.h:3463](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3463)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b5bcc27b6f4ca435).

- [`audio\dsp\firfilt_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L23230)

  Создайте object на основе прототипа Найквиста с квадратным корнем. Длина фильтра будет равна \(2 k m + 1 \) выборок с задержкой \( k m + 1 \) выборок.

  **Форма вызова [`firfilt_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L23230):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_create_rnyquist(input__type input__k input__m input__beta input__mu)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3322](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3322) · [liquid.h:3463](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3463)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_82f130d75afe61ee).

- [`audio\dsp\firfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6171)

  Уничтожить object фильтра и освободить всю внутреннюю memory.

  **Форма вызова [`firfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6171):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3376](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3376) · [liquid.h:3463](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3463)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_df1de0992401c170).

- [`audio\dsp\firfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15485)

  Выполнить векторное скалярное произведение внутреннего buffer и коэффициентов фильтра.

  **Форма вызова [`firfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15485):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_execute(input__q input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3411](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3411) · [liquid.h:3463](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3463)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c6e5e8be771fc922).

- [`audio\dsp\firfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15533)

  Выполнить фильтр на блоке входных выборок; разрешена операция на месте (_x и _y могут указывать на одно и то же место в memory)

  **Форма вызова [`firfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15533):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3426](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3426) · [liquid.h:3463](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3463)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_905bbbde8d50c675).

- [`audio\dsp\firfilt_rrrf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L15448)

  Выполнить фильтр по одной выборке, что эквивалентно push() и Execute().

  **Форма вызова [`firfilt_rrrf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L15448):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_execute_one(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3418](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3418) · [liquid.h:3463](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3463)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fe9eed2abab2740b).

- [`audio\dsp\firfilt_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L15433)

  Вычислите комплексную частотную характеристику object фильтра

  **Форма вызова [`firfilt_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L15433):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_freqresponse(input__q input__fc input__H)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3449](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3449) · [liquid.h:3463](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3463)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3e4d5eb91ae33efa).

- [`audio\dsp\firfilt_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L6161)

  Получить pointer на array коэффициентов

  **Форма вызова [`firfilt_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L6161):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_get_coefficients(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3440](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3440) · [liquid.h:3463](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3463)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2d2ce0cd69abe897).

- [`audio\dsp\firfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6193)

  Получить длину object фильтра (количество внутренних коэффициентов)

  **Форма вызова [`firfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6193):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_get_length(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3437](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3437) · [liquid.h:3463](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3463)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f7a5a2e135e5b594).

- [`audio\dsp\firfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15473)

  Получите выходное масштабирование для фильтра

  **Форма вызова [`firfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15473):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_get_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3391](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3391) · [liquid.h:3463](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3463)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_565ec4a5f25a8d3f).

- [`audio\dsp\firfilt_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15394)

  Вычислить и вернуть групповую задержку object фильтра

  **Форма вызова [`firfilt_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15394):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_groupdelay(input__q input__fc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3457](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3457) · [liquid.h:3463](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3463)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cf11060da82d4ad9).

- [`audio\dsp\firfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6177)

  Вывести информацию об object фильтра на стандартный вывод

  **Форма вызова [`firfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6177):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3382](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3382) · [liquid.h:3463](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3463)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_85c029c83ecba1ab).

- [`audio\dsp\firfilt_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L15418)

  Поместите образец во внутренний buffer object фильтра.

  **Форма вызова [`firfilt_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L15418):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_push(input__q input__x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3397](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3397) · [liquid.h:3463](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3463)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0f32362c67332295).

- [`audio\dsp\firfilt_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L15501)

  Воссоздайте object фильтра потенциально другой длины с другими коэффициентами. Если длина фильтра не изменяется, перераспределение memory не выполняется.

  **Форма вызова [`firfilt_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L15501):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_recreate(input__q input__h input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3363](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3363) · [liquid.h:3463](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3463)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8ab9c3a980fb247b).

- [`audio\dsp\firfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6183)

  Сбросить внутренний buffer object фильтра

  **Форма вызова [`firfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6183):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3379](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3379) · [liquid.h:3463](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3463)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8a58b4d614be3f7b).

- [`audio\dsp\firfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L15406)

  Установите выходное масштабирование для фильтра

  **Форма вызова [`firfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L15406):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_set_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3385](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3385) · [liquid.h:3463](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3463)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cd88b47facc6916f).

- [`audio\dsp\firfilt_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L15515)

  Записать блок выборок во внутренний buffer object фильтра.

  **Форма вызова [`firfilt_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L15515):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_write(input__q input__x input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3403](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3403) · [liquid.h:3463](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3463)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5f1fe5c42e0e0367).

<a id="family-dsp-hilbert"></a>
### Преобразование Hilbert

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Hilbert-decimator: `2×_n` вещественных входных отсчётов → `_n` комплексных. Interpolator: `_n` комплексных → `2×_n` вещественных. |
| `_y0`, `_y1` | Два вещественных выхода `c2r`: сохраняют нижнюю и верхнюю боковые полосы. |
| `_m`, `_as` | Полудлина FIR либо тип IIR-прототипа; подавление/неравномерность задаются в dB. |

- [`audio\dsp\firhilbf_c2r_execute`](../../docs/core_catalog/bindings/audio.lm2#L15565)

  Выполнить преобразование Гильберта (от сложного к реальному)

  **Форма вызова [`firhilbf_c2r_execute`](../../docs/core_catalog/bindings/audio.lm2#L15565):**

  ```lm2
  audio\dsp\liquid_dsp\firhilbf_c2r_execute(input__q input__x input__y0 input__y1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3629](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3629) · [liquid.h:3677](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3677)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ee124e5905b73827).

- [`audio\dsp\firhilbf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6204)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`firhilbf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6204):**

  ```lm2
  audio\dsp\liquid_dsp\firhilbf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3608](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3608) · [liquid.h:3677](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3677)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_557ff2f26e303421).

- [`audio\dsp\firhilbf_create`](../../docs/core_catalog/bindings/audio.lm2#L27404)

  Создайте object firhilb с определенной полудлиной фильтра и желаемым затуханием в полосе задерживания. Внутри object проектируется полуполосный фильтр, основанный на применении окна Кайзера-Бесселя к function sinc, чтобы гарантировать нули во всех смещенных от центра выборках с нечетным индексом.

  **Форма вызова [`firhilbf_create`](../../docs/core_catalog/bindings/audio.lm2#L27404):**

  ```lm2
  audio\dsp\liquid_dsp\firhilbf_create(input__m input__as)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3598](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3598) · [liquid.h:3677](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3677)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_85437751c9e1d940).

- [`audio\dsp\firhilbf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L15612)

  Выполнить дециматор преобразования Гильберта (от вещественного к комплексному)

  **Форма вызова [`firhilbf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L15612):**

  ```lm2
  audio\dsp\liquid_dsp\firhilbf_decim_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3639](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3639) · [liquid.h:3677](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3677)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1ebf094e6f062891).

- [`audio\dsp\firhilbf_decim_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15629)

  Выполнить дециматор преобразования Гильберта (от вещественного к комплексному) на блоке выборок

  **Форма вызова [`firhilbf_decim_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15629):**

  ```lm2
  audio\dsp\liquid_dsp\firhilbf_decim_execute_block(input__q input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3647](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3647) · [liquid.h:3677](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3677)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0bc22e1637b78f87).

- [`audio\dsp\firhilbf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6214)

  Уничтожьте преобразование Гильберта с конечной импульсной характеристикой, освободив всю внутренне выделенную memory и object.

  **Форма вызова [`firhilbf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6214):**

  ```lm2
  audio\dsp\liquid_dsp\firhilbf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3611](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3611) · [liquid.h:3677](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3677)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d557ad81326f707a).

- [`audio\dsp\firhilbf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L15548)

  Выполнить интерполятор преобразования Гильберта (от вещественного к комплексному)

  **Форма вызова [`firhilbf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L15548):**

  ```lm2
  audio\dsp\liquid_dsp\firhilbf_interp_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3658](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3658) · [liquid.h:3677](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3677)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_03136347b6782b82).

- [`audio\dsp\firhilbf_interp_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15597)

  Выполнить интерполятор преобразования Гильберта (от комплексного к действительному) на блоке выборок

  **Форма вызова [`firhilbf_interp_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15597):**

  ```lm2
  audio\dsp\liquid_dsp\firhilbf_interp_execute_block(input__q input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3666](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3666) · [liquid.h:3677](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3677)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_13b82574f0e2a6b2).

- [`audio\dsp\firhilbf_print`](../../docs/core_catalog/bindings/audio.lm2#L6220)

  Распечатать внутренние данные object firhilb на стандартный вывод

  **Форма вызова [`firhilbf_print`](../../docs/core_catalog/bindings/audio.lm2#L6220):**

  ```lm2
  audio\dsp\liquid_dsp\firhilbf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3615](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3615) · [liquid.h:3677](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3677)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8f4b14574955bfd0).

- [`audio\dsp\firhilbf_r2c_execute`](../../docs/core_catalog/bindings/audio.lm2#L15580)

  Выполнить преобразование Гильберта (от вещественного к комплексному)

  **Форма вызова [`firhilbf_r2c_execute`](../../docs/core_catalog/bindings/audio.lm2#L15580):**

  ```lm2
  audio\dsp\liquid_dsp\firhilbf_r2c_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3621](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3621) · [liquid.h:3677](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3677)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f78b6dc218f278a3).

- [`audio\dsp\firhilbf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6226)

  Сбросить внутреннее состояние object firhilb

  **Форма вызова [`firhilbf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6226):**

  ```lm2
  audio\dsp\liquid_dsp\firhilbf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3618](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3618) · [liquid.h:3677](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3677)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1e5f85a4b7c3471e).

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

- [`audio\dsp\firinterp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6237)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`firinterp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6237):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4353](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4353) · [liquid.h:4420](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4420)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_50ca09588bce9136).

- [`audio\dsp\firinterp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L28178)

  Создайте интерполятор из внешних коэффициентов. Внутри интерполятор создает банк многофазных фильтров для эффективной реализации повторной выборки входного сигнала. Если длина входного фильтра не кратна коэффициенту интерполяции \(M\), object внутренне дополняет коэффициенты нулями для компенсации.

  **Форма вызова [`firinterp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L28178):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_create(input__interp input__h input__h_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4309](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4309) · [liquid.h:4420](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4420)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cfd7129cd59d4d0c).

- [`audio\dsp\firinterp_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L28649)

  Создайте интерполятор из прототипа прототипа фильтра (оконная function Кайзера-Бесселя)

  **Форма вызова [`firinterp_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L28649):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_create_kaiser(input__interp input__m input__as)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4322](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4322) · [liquid.h:4420](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4420)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ae0f9f3b5e3e8a9a).

- [`audio\dsp\firinterp_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L30150)

  Создайте object линейного интерполятора

  **Форма вызова [`firinterp_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L30150):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_create_linear(input__interp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4343](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4343) · [liquid.h:4420](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4420)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_12e44c5b8e43cdf8).

- [`audio\dsp\firinterp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L23097)

  Создайте object интерполятора из прототипа фильтра

  **Форма вызова [`firinterp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L23097):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_create_prototype(input__type input__interp input__m input__beta input__dt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4331](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4331) · [liquid.h:4420](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4420)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fddc6f096bdc4001).

- [`audio\dsp\firinterp_cccf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L30116)

  Создайте object интерполятора окна

  **Форма вызова [`firinterp_cccf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L30116):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_create_window(input__interp input__m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4347](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4347) · [liquid.h:4420](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4420)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2d45f92030c3c384).

- [`audio\dsp\firinterp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6247)

  Уничтожить object фиринтерпа, освободив всю внутреннюю memory.

  **Форма вызова [`firinterp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6247):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4356](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4356) · [liquid.h:4420](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4420)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a71f66c757a302ee).

- [`audio\dsp\firinterp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15657)

  Выполнить интерполяцию на одном входном отсчете и записать \(M\) выходные отсчеты (\(M\) — коэффициент интерполяции)

  **Форма вызова [`firinterp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15657):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4383](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4383) · [liquid.h:4420](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4420)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1ef9bb839ab1d3e2).

- [`audio\dsp\firinterp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15700)

  Выполните интерполяцию на блоке входных выборок, увеличив частоту дискретизации входных данных на коэффициент интерполяции \(M\).

  **Форма вызова [`firinterp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15700):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_execute_block(input__q input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4392](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4392) · [liquid.h:4420](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4420)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bbd8526b6f8be331).

- [`audio\dsp\firinterp_cccf_flush`](../../docs/core_catalog/bindings/audio.lm2#L15682)

  Выполнить интерполяцию с нулевым входным значением (например, очистить внутреннее состояние)

  **Форма вызова [`firinterp_cccf_flush`](../../docs/core_catalog/bindings/audio.lm2#L15682):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_flush(input__q input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4403](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4403) · [liquid.h:4420](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4420)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bf6a0bf12fa9a44a).

- [`audio\dsp\firinterp_cccf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L6269)

  Получить коэффициент интерполяции

  **Форма вызова [`firinterp_cccf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L6269):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_get_interp_rate(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4365](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4365) · [liquid.h:4420](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4420)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_95b952ca94d77f7c).

- [`audio\dsp\firinterp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15670)

  Получите выходное масштабирование для интерполятора

  **Форма вызова [`firinterp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15670):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_get_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4377](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4377) · [liquid.h:4420](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4420)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_737fb14432c6f5bf).

- [`audio\dsp\firinterp_cccf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L6275)

  Получить длину подфильтра (длину каждого многофазного фильтра)

  **Форма вызова [`firinterp_cccf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L6275):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_get_sub_len(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4368](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4368) · [liquid.h:4420](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4420)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2b7657612e8cd0a9).

- [`audio\dsp\firinterp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6253)

  Распечатать внутренние свойства object fiinterp на стандартный вывод

  **Форма вызова [`firinterp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6253):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4359](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4359) · [liquid.h:4420](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4420)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_010087db6e093286).

- [`audio\dsp\firinterp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6259)

  Сбросить внутреннее состояние

  **Форма вызова [`firinterp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6259):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4362](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4362) · [liquid.h:4420](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4420)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_430db40c921e2edc).

- [`audio\dsp\firinterp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L15642)

  Установите выходное масштабирование для интерполятора

  **Форма вызова [`firinterp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L15642):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_set_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4371](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4371) · [liquid.h:4420](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4420)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d279c60515a5799e).

- [`audio\dsp\firinterp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6286)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`firinterp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6286):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4353](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4353) · [liquid.h:4415](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4415)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0d2e4560dbc4b29b).

- [`audio\dsp\firinterp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L28386)

  Создайте интерполятор из внешних коэффициентов. Внутри интерполятор создает банк многофазных фильтров для эффективной реализации повторной выборки входного сигнала. Если длина входного фильтра не кратна коэффициенту интерполяции \(M\), object внутренне дополняет коэффициенты нулями для компенсации.

  **Форма вызова [`firinterp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L28386):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_create(input__interp input__h input__h_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4309](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4309) · [liquid.h:4415](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4415)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_83c4027163ea08ad).

- [`audio\dsp\firinterp_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L28663)

  Создайте интерполятор из прототипа прототипа фильтра (оконная function Кайзера-Бесселя)

  **Форма вызова [`firinterp_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L28663):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_create_kaiser(input__interp input__m input__as)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4322](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4322) · [liquid.h:4415](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4415)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2dd9c1ec518e09cd).

- [`audio\dsp\firinterp_crcf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L30160)

  Создайте object линейного интерполятора

  **Форма вызова [`firinterp_crcf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L30160):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_create_linear(input__interp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4343](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4343) · [liquid.h:4415](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4415)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a3348b36b1dc7ec6).

- [`audio\dsp\firinterp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L23115)

  Создайте object интерполятора из прототипа фильтра

  **Форма вызова [`firinterp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L23115):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_create_prototype(input__type input__interp input__m input__beta input__dt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4331](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4331) · [liquid.h:4415](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4415)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_abac0b34b7173333).

- [`audio\dsp\firinterp_crcf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L30128)

  Создайте object интерполятора окна

  **Форма вызова [`firinterp_crcf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L30128):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_create_window(input__interp input__m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4347](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4347) · [liquid.h:4415](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4415)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eac7316b4f2185ee).

- [`audio\dsp\firinterp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6296)

  Уничтожить object фиринтерпа, освободив всю внутреннюю memory.

  **Форма вызова [`firinterp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6296):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4356](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4356) · [liquid.h:4415](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4415)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_264c4edcd67950e2).

- [`audio\dsp\firinterp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15715)

  Выполнить интерполяцию на одном входном отсчете и записать \(M\) выходные отсчеты (\(M\) — коэффициент интерполяции)

  **Форма вызова [`firinterp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15715):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4383](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4383) · [liquid.h:4415](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4415)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0ce6fe80a8303c43).

- [`audio\dsp\firinterp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15759)

  Выполните интерполяцию на блоке входных выборок, увеличив частоту дискретизации входных данных на коэффициент интерполяции \(M\).

  **Форма вызова [`firinterp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15759):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_execute_block(input__q input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4392](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4392) · [liquid.h:4415](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4415)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_23efcb9ee42e7069).

- [`audio\dsp\firinterp_crcf_flush`](../../docs/core_catalog/bindings/audio.lm2#L15741)

  Выполнить интерполяцию с нулевым входным значением (например, очистить внутреннее состояние)

  **Форма вызова [`firinterp_crcf_flush`](../../docs/core_catalog/bindings/audio.lm2#L15741):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_flush(input__q input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4403](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4403) · [liquid.h:4415](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4415)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bb715d7c84af20fc).

- [`audio\dsp\firinterp_crcf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L6318)

  Получить коэффициент интерполяции

  **Форма вызова [`firinterp_crcf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L6318):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_get_interp_rate(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4365](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4365) · [liquid.h:4415](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4415)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9afd2391dc46da3f).

- [`audio\dsp\firinterp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15772)

  Получите выходное масштабирование для интерполятора

  **Форма вызова [`firinterp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15772):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_get_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4377](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4377) · [liquid.h:4415](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4415)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8687bbf477f01ef8).

- [`audio\dsp\firinterp_crcf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L6324)

  Получить длину подфильтра (длину каждого многофазного фильтра)

  **Форма вызова [`firinterp_crcf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L6324):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_get_sub_len(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4368](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4368) · [liquid.h:4415](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4415)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9c9dd221bd342458).

- [`audio\dsp\firinterp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6302)

  Распечатать внутренние свойства object fiinterp на стандартный вывод

  **Форма вызова [`firinterp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6302):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4359](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4359) · [liquid.h:4415](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4415)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_751d178a94e6c86f).

- [`audio\dsp\firinterp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6308)

  Сбросить внутреннее состояние

  **Форма вызова [`firinterp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6308):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4362](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4362) · [liquid.h:4415](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4415)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8340754c95731392).

- [`audio\dsp\firinterp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L15728)

  Установите выходное масштабирование для интерполятора

  **Форма вызова [`firinterp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L15728):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_set_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4371](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4371) · [liquid.h:4415](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4415)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4337277aacb941be).

- [`audio\dsp\firinterp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6335)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`firinterp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6335):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4353](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4353) · [liquid.h:4410](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4410)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1737ebb6ed896acf).

- [`audio\dsp\firinterp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L28402)

  Создайте интерполятор из внешних коэффициентов. Внутри интерполятор создает банк многофазных фильтров для эффективной реализации повторной выборки входного сигнала. Если длина входного фильтра не кратна коэффициенту интерполяции \(M\), object внутренне дополняет коэффициенты нулями для компенсации.

  **Форма вызова [`firinterp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L28402):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_create(input__interp input__h input__h_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4309](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4309) · [liquid.h:4410](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4410)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_24c9e7eead3c3a39).

- [`audio\dsp\firinterp_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L28677)

  Создайте интерполятор из прототипа прототипа фильтра (оконная function Кайзера-Бесселя)

  **Форма вызова [`firinterp_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L28677):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_create_kaiser(input__interp input__m input__as)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4322](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4322) · [liquid.h:4410](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4410)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d5d6d24c43fccc4e).

- [`audio\dsp\firinterp_rrrf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L30170)

  Создайте object линейного интерполятора

  **Форма вызова [`firinterp_rrrf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L30170):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_create_linear(input__interp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4343](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4343) · [liquid.h:4410](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4410)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7bfe88ae7fd333aa).

- [`audio\dsp\firinterp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L23133)

  Создайте object интерполятора из прототипа фильтра

  **Форма вызова [`firinterp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L23133):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_create_prototype(input__type input__interp input__m input__beta input__dt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4331](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4331) · [liquid.h:4410](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4410)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2dfb6ec7333d18c7).

- [`audio\dsp\firinterp_rrrf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L30140)

  Создайте object интерполятора окна

  **Форма вызова [`firinterp_rrrf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L30140):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_create_window(input__interp input__m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4347](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4347) · [liquid.h:4410](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4410)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_de35a8a6ff1babcd).

- [`audio\dsp\firinterp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6345)

  Уничтожить object фиринтерпа, освободив всю внутреннюю memory.

  **Форма вызова [`firinterp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6345):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4356](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4356) · [liquid.h:4410](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4410)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_58b399811ffc8cb1).

- [`audio\dsp\firinterp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15800)

  Выполнить интерполяцию на одном входном отсчете и записать \(M\) выходные отсчеты (\(M\) — коэффициент интерполяции)

  **Форма вызова [`firinterp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15800):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4383](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4383) · [liquid.h:4410](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4410)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b20c6d67334234ea).

- [`audio\dsp\firinterp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15843)

  Выполните интерполяцию на блоке входных выборок, увеличив частоту дискретизации входных данных на коэффициент интерполяции \(M\).

  **Форма вызова [`firinterp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15843):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4392](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4392) · [liquid.h:4410](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4410)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_38a8bc6c91c76e4e).

- [`audio\dsp\firinterp_rrrf_flush`](../../docs/core_catalog/bindings/audio.lm2#L15825)

  Выполнить интерполяцию с нулевым входным значением (например, очистить внутреннее состояние)

  **Форма вызова [`firinterp_rrrf_flush`](../../docs/core_catalog/bindings/audio.lm2#L15825):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_flush(input__q input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4403](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4403) · [liquid.h:4410](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4410)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2f772bba6c7fd0ae).

- [`audio\dsp\firinterp_rrrf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L6367)

  Получить коэффициент интерполяции

  **Форма вызова [`firinterp_rrrf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L6367):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_get_interp_rate(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4365](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4365) · [liquid.h:4410](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4410)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_68448050cf543af3).

- [`audio\dsp\firinterp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15813)

  Получите выходное масштабирование для интерполятора

  **Форма вызова [`firinterp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15813):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_get_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4377](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4377) · [liquid.h:4410](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4410)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b2fb1f77f1b344ed).

- [`audio\dsp\firinterp_rrrf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L6373)

  Получить длину подфильтра (длину каждого многофазного фильтра)

  **Форма вызова [`firinterp_rrrf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L6373):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_get_sub_len(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4368](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4368) · [liquid.h:4410](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4410)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8d77e9272cf68166).

- [`audio\dsp\firinterp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6351)

  Распечатать внутренние свойства object fiinterp на стандартный вывод

  **Форма вызова [`firinterp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6351):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4359](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4359) · [liquid.h:4410](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4410)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e134f21b2a7a76c9).

- [`audio\dsp\firinterp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6357)

  Сбросить внутреннее состояние

  **Форма вызова [`firinterp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6357):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4362](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4362) · [liquid.h:4410](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4410)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_177877a5e8b86521).

- [`audio\dsp\firinterp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L15785)

  Установите выходное масштабирование для интерполятора

  **Форма вызова [`firinterp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L15785):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_set_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4371](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4371) · [liquid.h:4410](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4410)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ef3b120b1066e0cd).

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

- [`audio\dsp\firpfb_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6384)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`firpfb_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6384):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4219](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4219) · [liquid.h:4290](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4290)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_374a4b65fc94500a).

- [`audio\dsp\firpfb_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L28193)

  Создайте object firpfb с подфильтрами _num_filters, каждый из которых имеет ровно _h_len/_num_filters коэффициенты из внешнего array коэффициентов, кратных _num_filters), _h_len >= _num_filters.

  **Форма вызова [`firpfb_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L28193):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_create(input__num_filters input__h input__h_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4150](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4150) · [liquid.h:4290](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4290)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7d3856b0a947b61a).

- [`audio\dsp\firpfb_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30585)

  Создайте object firpfb с помощью method проектирования оконного синхрофильтра Кайзера-Бесселя, используя значения по умолчанию для частоты среза и затухания в полосе задерживания. Это эквивалентно: FIRPFB(_create_kaiser)(_M, _m, 0.5, 60.0) , который создает фильтр Найквиста на соответствующей частоте среза.

  **Форма вызова [`firpfb_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30585):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_create_default(input__num_filters input__m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4161](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4161) · [liquid.h:4290](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4290)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_535cb470b49d579f).

- [`audio\dsp\firpfb_cccf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L23469)

  Создать на основе прототипа Найквиста производной с квадратным корнем

  **Форма вызова [`firpfb_cccf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L23469):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_create_drnyquist(input__type input__num_filters input__k input__m input__beta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4194](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4194) · [liquid.h:4290](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4290)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1923bab3a7aca921).

- [`audio\dsp\firpfb_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L28859)

  Создайте object firpfb, используя method проектирования оконного фильтра Sinc Кайзера-Бесселя.

  **Форма вызова [`firpfb_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L28859):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_create_kaiser(input__num_filters input__m input__fc input__as)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4171](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4171) · [liquid.h:4290](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4290)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_47b007beec7593e5).

- [`audio\dsp\firpfb_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L23479)

  Создайте firpfb из прототипа Найквиста с квадратным корнем

  **Форма вызова [`firpfb_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L23479):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_create_rnyquist(input__type input__num_filters input__k input__m input__beta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4182](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4182) · [liquid.h:4290](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4290)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_505793b252ff18db).

- [`audio\dsp\firpfb_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6394)

  Уничтожить object firpfb, освободив всю внутреннюю memory и уничтожив все внутренние object.

  **Форма вызова [`firpfb_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6394):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4222](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4222) · [liquid.h:4290](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4290)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4f8e034e7e9d0223).

- [`audio\dsp\firpfb_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15912)

  Выполнить векторное скалярное произведение внутреннего buffer фильтра и коэффициентов, используя коэффициенты из подфильтра с index _i.

  **Форма вызова [`firpfb_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15912):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_execute(input__q input__i input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4257](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4257) · [liquid.h:4290](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4290)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e2455bee2519c6d5).

- [`audio\dsp\firpfb_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15950)

  Выполните фильтр на блоке входных выборок, используя index _i. Разрешена операция на месте (_x и _y могут указывать на одно и то же место в memory)

  **Форма вызова [`firpfb_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15950):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_execute_block(input__q input__i input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4266](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4266) · [liquid.h:4290](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4290)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_54bcea6d84edb771).

- [`audio\dsp\firpfb_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15881)

  Получите выходное масштабирование для фильтра

  **Форма вызова [`firpfb_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15881):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_get_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4235](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4235) · [liquid.h:4290](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4290)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5c06ba471c00569e).

- [`audio\dsp\firpfb_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6400)

  Распечатать parameter object firpfb на стандартный вывод

  **Форма вызова [`firpfb_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6400):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4226](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4226) · [liquid.h:4290](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4290)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4ce8b2ff3c9d8483).

- [`audio\dsp\firpfb_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L15868)

  Поместите образец во внутренний buffer object фильтра.

  **Форма вызова [`firpfb_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L15868):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_push(input__q input__x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4244](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4244) · [liquid.h:4290](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4290)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8e973f82d6662333).

- [`audio\dsp\firpfb_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L15930)

  Воссоздайте object firpfb потенциально другой длины с другими коэффициентами. Если длина фильтра не изменяется, перераспределение memory не выполняется. кратное _num_filters), _h_len >= _num_filters

  **Форма вызова [`firpfb_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L15930):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_recreate(input__q input__num_filters input__h input__h_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4206](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4206) · [liquid.h:4290](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4290)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_418b491c4bea6abc).

- [`audio\dsp\firpfb_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6406)

  Сбросить внутренний buffer object firpfb

  **Форма вызова [`firpfb_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6406):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4241](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4241) · [liquid.h:4290](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4290)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ebf1def19901aeac).

- [`audio\dsp\firpfb_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L15856)

  Установите выходное масштабирование для фильтра

  **Форма вызова [`firpfb_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L15856):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_set_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4229](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4229) · [liquid.h:4290](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4290)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_73f87dad0686a222).

- [`audio\dsp\firpfb_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L15896)

  Записать блок сэмплов во внутренний buffer object.

  **Форма вызова [`firpfb_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L15896):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_write(input__q input__x input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4250](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4250) · [liquid.h:4290](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4290)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_532e1d7216cd36dc).

- [`audio\dsp\firpfb_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6417)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`firpfb_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6417):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4219](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4219) · [liquid.h:4285](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4285)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d7aef14c56452593).

- [`audio\dsp\firpfb_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L28417)

  Создайте object firpfb с подфильтрами _num_filters, каждый из которых имеет ровно _h_len/_num_filters коэффициенты из внешнего array коэффициентов, кратных _num_filters), _h_len >= _num_filters.

  **Форма вызова [`firpfb_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L28417):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_create(input__num_filters input__h input__h_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4150](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4150) · [liquid.h:4285](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4285)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_22bdeffd9b23e92e).

- [`audio\dsp\firpfb_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30599)

  Создайте object firpfb с помощью method проектирования оконного синхрофильтра Кайзера-Бесселя, используя значения по умолчанию для частоты среза и затухания в полосе задерживания. Это эквивалентно: FIRPFB(_create_kaiser)(_M, _m, 0.5, 60.0) , который создает фильтр Найквиста на соответствующей частоте среза.

  **Форма вызова [`firpfb_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30599):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_create_default(input__num_filters input__m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4161](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4161) · [liquid.h:4285](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4285)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2cafc23b3c8668fa).

- [`audio\dsp\firpfb_crcf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L23497)

  Создать на основе прототипа Найквиста производной с квадратным корнем

  **Форма вызова [`firpfb_crcf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L23497):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_create_drnyquist(input__type input__num_filters input__k input__m input__beta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4194](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4194) · [liquid.h:4285](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4285)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3028adf02712ea18).

- [`audio\dsp\firpfb_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L28875)

  Создайте object firpfb, используя method проектирования оконного фильтра Sinc Кайзера-Бесселя.

  **Форма вызова [`firpfb_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L28875):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_create_kaiser(input__num_filters input__m input__fc input__as)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4171](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4171) · [liquid.h:4285](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4285)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e7dd8c45ae569d78).

- [`audio\dsp\firpfb_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L23507)

  Создайте firpfb из прототипа Найквиста с квадратным корнем

  **Форма вызова [`firpfb_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L23507):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_create_rnyquist(input__type input__num_filters input__k input__m input__beta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4182](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4182) · [liquid.h:4285](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4285)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_576d9ab4ac2225fd).

- [`audio\dsp\firpfb_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6427)

  Уничтожить object firpfb, освободив всю внутреннюю memory и уничтожив все внутренние object.

  **Форма вызова [`firpfb_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6427):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4222](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4222) · [liquid.h:4285](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4285)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1d111f51651ebda4).

- [`audio\dsp\firpfb_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L16020)

  Выполнить векторное скалярное произведение внутреннего buffer фильтра и коэффициентов, используя коэффициенты из подфильтра с index _i.

  **Форма вызова [`firpfb_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L16020):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_execute(input__q input__i input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4257](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4257) · [liquid.h:4285](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4285)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f68e634de2620bf0).

- [`audio\dsp\firpfb_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L16040)

  Выполните фильтр на блоке входных выборок, используя index _i. Разрешена операция на месте (_x и _y могут указывать на одно и то же место в memory)

  **Форма вызова [`firpfb_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L16040):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_execute_block(input__q input__i input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4266](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4266) · [liquid.h:4285](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4285)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e5cc65f424871cbb).

- [`audio\dsp\firpfb_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L16004)

  Получите выходное масштабирование для фильтра

  **Форма вызова [`firpfb_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L16004):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_get_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4235](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4235) · [liquid.h:4285](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4285)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_53e398951b41991e).

- [`audio\dsp\firpfb_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6433)

  Распечатать parameter object firpfb на стандартный вывод

  **Форма вызова [`firpfb_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6433):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4226](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4226) · [liquid.h:4285](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4285)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_718ffa200b8a6a8e).

- [`audio\dsp\firpfb_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L15963)

  Поместите образец во внутренний buffer object фильтра.

  **Форма вызова [`firpfb_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L15963):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_push(input__q input__x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4244](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4244) · [liquid.h:4285](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4285)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eddc8d3d888120f7).

- [`audio\dsp\firpfb_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L16058)

  Воссоздайте object firpfb потенциально другой длины с другими коэффициентами. Если длина фильтра не изменяется, перераспределение memory не выполняется. кратное _num_filters), _h_len >= _num_filters

  **Форма вызова [`firpfb_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L16058):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_recreate(input__q input__num_filters input__h input__h_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4206](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4206) · [liquid.h:4285](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4285)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_46f9477ba7f6d0d9).

- [`audio\dsp\firpfb_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6439)

  Сбросить внутренний buffer object firpfb

  **Форма вызова [`firpfb_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6439):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4241](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4241) · [liquid.h:4285](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4285)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c14cc3e9b18f86e9).

- [`audio\dsp\firpfb_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L15976)

  Установите выходное масштабирование для фильтра

  **Форма вызова [`firpfb_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L15976):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_set_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4229](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4229) · [liquid.h:4285](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4285)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_88c1a67a65678ce1).

- [`audio\dsp\firpfb_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L15991)

  Записать блок сэмплов во внутренний buffer object.

  **Форма вызова [`firpfb_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L15991):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_write(input__q input__x input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4250](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4250) · [liquid.h:4285](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4285)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_29caad42bcf98604).

- [`audio\dsp\firpfb_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6450)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`firpfb_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6450):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4219](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4219) · [liquid.h:4280](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4280)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f4da3078c8f25cbc).

- [`audio\dsp\firpfb_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L28432)

  Создайте object firpfb с подфильтрами _num_filters, каждый из которых имеет ровно _h_len/_num_filters коэффициенты из внешнего array коэффициентов, кратных _num_filters), _h_len >= _num_filters.

  **Форма вызова [`firpfb_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L28432):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_create(input__num_filters input__h input__h_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4150](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4150) · [liquid.h:4280](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4280)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_df2f9e66c067926b).

- [`audio\dsp\firpfb_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30613)

  Создайте object firpfb с помощью method проектирования оконного синхрофильтра Кайзера-Бесселя, используя значения по умолчанию для частоты среза и затухания в полосе задерживания. Это эквивалентно: FIRPFB(_create_kaiser)(_M, _m, 0.5, 60.0) , который создает фильтр Найквиста на соответствующей частоте среза.

  **Форма вызова [`firpfb_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30613):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_create_default(input__num_filters input__m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4161](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4161) · [liquid.h:4280](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4280)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7ebb5da4e690af2c).

- [`audio\dsp\firpfb_rrrf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L23525)

  Создать на основе прототипа Найквиста производной с квадратным корнем

  **Форма вызова [`firpfb_rrrf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L23525):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_create_drnyquist(input__type input__num_filters input__k input__m input__beta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4194](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4194) · [liquid.h:4280](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4280)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ae5772a97400c48a).

- [`audio\dsp\firpfb_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L28891)

  Создайте object firpfb, используя method проектирования оконного фильтра Sinc Кайзера-Бесселя.

  **Форма вызова [`firpfb_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L28891):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_create_kaiser(input__num_filters input__m input__fc input__as)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4171](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4171) · [liquid.h:4280](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4280)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_87a9c9ee57ae69df).

- [`audio\dsp\firpfb_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L23535)

  Создайте firpfb из прототипа Найквиста с квадратным корнем

  **Форма вызова [`firpfb_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L23535):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_create_rnyquist(input__type input__num_filters input__k input__m input__beta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4182](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4182) · [liquid.h:4280](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4280)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_887e3029a08522b9).

- [`audio\dsp\firpfb_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6460)

  Уничтожить object firpfb, освободив всю внутреннюю memory и уничтожив все внутренние object.

  **Форма вызова [`firpfb_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6460):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4222](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4222) · [liquid.h:4280](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4280)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6640c9b7716925c6).

- [`audio\dsp\firpfb_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L16127)

  Выполнить векторное скалярное произведение внутреннего buffer фильтра и коэффициентов, используя коэффициенты из подфильтра с index _i.

  **Форма вызова [`firpfb_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L16127):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_execute(input__q input__i input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4257](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4257) · [liquid.h:4280](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4280)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_745b5f3bacce4c62).

- [`audio\dsp\firpfb_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L16165)

  Выполните фильтр на блоке входных выборок, используя index _i. Разрешена операция на месте (_x и _y могут указывать на одно и то же место в memory)

  **Форма вызова [`firpfb_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L16165):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_execute_block(input__q input__i input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4266](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4266) · [liquid.h:4280](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4280)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2d089bc2cc62f95b).

- [`audio\dsp\firpfb_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L16096)

  Получите выходное масштабирование для фильтра

  **Форма вызова [`firpfb_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L16096):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_get_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4235](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4235) · [liquid.h:4280](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4280)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_852345377d1cab84).

- [`audio\dsp\firpfb_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6466)

  Распечатать parameter object firpfb на стандартный вывод

  **Форма вызова [`firpfb_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6466):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4226](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4226) · [liquid.h:4280](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4280)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_85d0d641864da446).

- [`audio\dsp\firpfb_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L16083)

  Поместите образец во внутренний buffer object фильтра.

  **Форма вызова [`firpfb_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L16083):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_push(input__q input__x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4244](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4244) · [liquid.h:4280](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4280)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_301c8d3cd0d36450).

- [`audio\dsp\firpfb_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L16145)

  Воссоздайте object firpfb потенциально другой длины с другими коэффициентами. Если длина фильтра не изменяется, перераспределение memory не выполняется. кратное _num_filters), _h_len >= _num_filters

  **Форма вызова [`firpfb_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L16145):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_recreate(input__q input__num_filters input__h input__h_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4206](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4206) · [liquid.h:4280](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4280)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6f566bddf06bb44f).

- [`audio\dsp\firpfb_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6472)

  Сбросить внутренний buffer object firpfb

  **Форма вызова [`firpfb_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6472):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4241](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4241) · [liquid.h:4280](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4280)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_75100551d0ef1780).

- [`audio\dsp\firpfb_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L16071)

  Установите выходное масштабирование для фильтра

  **Форма вызова [`firpfb_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L16071):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_set_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4229](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4229) · [liquid.h:4280](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4280)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_79bc27dd013805d1).

- [`audio\dsp\firpfb_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L16111)

  Записать блок сэмплов во внутренний buffer object.

  **Форма вызова [`firpfb_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L16111):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_write(input__q input__x input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4250](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4250) · [liquid.h:4280](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4280)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_822a6e42c212bc57).

<a id="family-dsp-firpfbch"></a>
### Разделение и объединение каналов

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_M`, `_m` | Число каналов и полудлина прототипа фильтра. |
| `_x`, `_y` | Буферы анализа/синтеза каналов. Для `firpfbch` блок содержит M отсчётов; у `firpfbch2` одна сторона содержит M/2, другая M. |
| `_h`, `_p` | `_p` — число коэффициентов на канал; `_h` содержит `_M × _p` коэффициентов прототипа. |
| `_type`, `_ftype`, `_beta`, `_As` | Режим анализа/синтеза, тип прототипа, roll-off и подавление в dB. |

- [`audio\dsp\firpfbch2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6483)

  Копировать object рекурсивно, включая все внутренние object и состояние

  **Форма вызова [`firpfbch2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6483):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch2_crcf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9584](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9584) · [liquid.h:9615](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9615)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b6fa894d8b483d68).

- [`audio\dsp\firpfbch2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L23374)

  Создайте object firpfbch2 с фильтром-прототипом из внешних коэффициентов.

  **Форма вызова [`firpfbch2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L23374):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch2_crcf_create(input__type input__M input__m input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9563) · [liquid.h:9615](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9615)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dda3496480d32a7a).

- [`audio\dsp\firpfbch2_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L22992)

  Создайте object firpfbch2, используя прототип окна Kaiser.

  **Форма вызова [`firpfbch2_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L22992):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch2_crcf_create_kaiser(input__type input__M input__m input__As)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9574](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9574) · [liquid.h:9615](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9615)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d3b397b9b888e1f7).

- [`audio\dsp\firpfbch2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6493)

  Уничтожить object firpfbch2, освободив внутреннюю memory.

  **Форма вызова [`firpfbch2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6493):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch2_crcf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9587](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9587) · [liquid.h:9615](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9615)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_83a75b4ff76f403f).

- [`audio\dsp\firpfbch2_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L16180)

  Выполнить канализатор банка фильтров LIQUID_ANALYZER: вход: M/2, выход: M LIQUID_SYNTHESIZER: вход: M, выход: M/2

  **Форма вызова [`firpfbch2_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L16180):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch2_crcf_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9605](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9605) · [liquid.h:9615](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9615)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_86de8c1f934bdb97).

- [`audio\dsp\firpfbch2_crcf_get_M`](../../docs/core_catalog/bindings/audio.lm2#L6521)

  Получить количество каналов, М

  **Форма вызова [`firpfbch2_crcf_get_M`](../../docs/core_catalog/bindings/audio.lm2#L6521):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch2_crcf_get_M(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9599](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9599) · [liquid.h:9615](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9615)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5aa18c15ba00ddfd).

- [`audio\dsp\firpfbch2_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L6527)

  Получить полудлину фильтра-прототипа, м

  **Форма вызова [`firpfbch2_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L6527):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch2_crcf_get_m(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9602](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9602) · [liquid.h:9615](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9615)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3d2c4149566306d2).

- [`audio\dsp\firpfbch2_crcf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L6499)

  Получите type: LIQUID_ANALYZER или LIQUID_SYNTHESIZER.

  **Форма вызова [`firpfbch2_crcf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L6499):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch2_crcf_get_type(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9596](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9596) · [liquid.h:9615](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9615)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_919a5765ef357e4b).

- [`audio\dsp\firpfbch2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6505)

  Распечатать внутренние данные object firpfbch2

  **Форма вызова [`firpfbch2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6505):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch2_crcf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9593](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9593) · [liquid.h:9615](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9615)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6f25e83d0e85efb6).

- [`audio\dsp\firpfbch2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6511)

  Сброс внутренних компонентов object firpfbch2

  **Форма вызова [`firpfbch2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6511):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch2_crcf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9590](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9590) · [liquid.h:9615](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9615)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3304d2ce9163f17d).

- [`audio\dsp\firpfbch_cccf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L16195)

  Выполнить банк фильтров в качестве анализатора блока образцов.

  **Форма вызова [`firpfbch_cccf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L16195):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_cccf_analyzer_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9525](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9525) · [liquid.h:9539](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9539)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a033093e476fed81).

- [`audio\dsp\firpfbch_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L23357)

  Создайте object канализатора многофазного банка фильтров с конечной импульсной характеристикой из внешних коэффициентов

  **Форма вызова [`firpfbch_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L23357):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_cccf_create(input__type input__M input__p input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9473) · [liquid.h:9539](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9539)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7d78560a1c02c9bb).

- [`audio\dsp\firpfbch_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L23008)

  Создайте object-канализатор многофазного банка фильтров FIR с прототипом фильтра на основе оконного проекта Кайзера.

  **Форма вызова [`firpfbch_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L23008):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_cccf_create_kaiser(input__type input__M input__m input__As)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9484](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9484) · [liquid.h:9539](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9539)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b45d70ec22528dcc).

- [`audio\dsp\firpfbch_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L23285)

  Создайте object канализатора многофазного банка фильтров FIR с прототипом фильтра корня-Найквиста.

  **Форма вызова [`firpfbch_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L23285):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_cccf_create_rnyquist(input__type input__M input__m input__beta input__ftype)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9495](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9495) · [liquid.h:9539](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9539)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_de8dc143be16cc6f).

- [`audio\dsp\firpfbch_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6538)

  Уничтожить object firpfbch

  **Форма вызова [`firpfbch_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6538):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_cccf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9508](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9508) · [liquid.h:9539](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9539)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e993a4d58afa3d9c).

- [`audio\dsp\firpfbch_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6544)

  Вывести внутренние parameter firpfbch на стандартный вывод

  **Форма вызова [`firpfbch_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6544):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_cccf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9514](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9514) · [liquid.h:9539](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9539)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5737dda9e08ac93e).

- [`audio\dsp\firpfbch_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6550)

  Очистить/сбросить внутреннее состояние firpfbch

  **Форма вызова [`firpfbch_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6550):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_cccf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9511](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9511) · [liquid.h:9539](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9539)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_821684fecf3cab3b).

- [`audio\dsp\firpfbch_cccf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L16203)

  Выполнить банк фильтров как синтезатор на блоке сэмплов

  **Форма вызова [`firpfbch_cccf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L16203):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_cccf_synthesizer_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9517](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9517) · [liquid.h:9539](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9539)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c9859e51e3df01aa).

- [`audio\dsp\firpfbch_crcf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L16218)

  Выполнить банк фильтров в качестве анализатора блока образцов.

  **Форма вызова [`firpfbch_crcf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L16218):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_crcf_analyzer_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9525](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9525) · [liquid.h:9534](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9534)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3494704b45ec0aa6).

- [`audio\dsp\firpfbch_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L23390)

  Создайте object канализатора многофазного банка фильтров с конечной импульсной характеристикой из внешних коэффициентов

  **Форма вызова [`firpfbch_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L23390):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_crcf_create(input__type input__M input__p input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9473) · [liquid.h:9534](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9534)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c838dc848e42c8f0).

- [`audio\dsp\firpfbch_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L23024)

  Создайте object-канализатор многофазного банка фильтров FIR с прототипом фильтра на основе оконного проекта Кайзера.

  **Форма вызова [`firpfbch_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L23024):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_crcf_create_kaiser(input__type input__M input__m input__As)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9484](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9484) · [liquid.h:9534](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9534)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8d00a9492c657a5e).

- [`audio\dsp\firpfbch_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L23303)

  Создайте object канализатора многофазного банка фильтров FIR с прототипом фильтра корня-Найквиста.

  **Форма вызова [`firpfbch_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L23303):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_crcf_create_rnyquist(input__type input__M input__m input__beta input__ftype)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9495](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9495) · [liquid.h:9534](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9534)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1255322d560564b9).

- [`audio\dsp\firpfbch_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6561)

  Уничтожить object firpfbch

  **Форма вызова [`firpfbch_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6561):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_crcf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9508](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9508) · [liquid.h:9534](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9534)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3418df1ccd5df5a5).

- [`audio\dsp\firpfbch_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6567)

  Вывести внутренние parameter firpfbch на стандартный вывод

  **Форма вызова [`firpfbch_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6567):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_crcf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9514](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9514) · [liquid.h:9534](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9534)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cca54de91dd328ca).

- [`audio\dsp\firpfbch_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6573)

  Очистить/сбросить внутреннее состояние firpfbch

  **Форма вызова [`firpfbch_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6573):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_crcf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9511](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9511) · [liquid.h:9534](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9534)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dcfea3bef9f0db94).

- [`audio\dsp\firpfbch_crcf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L16226)

  Выполнить банк фильтров как синтезатор на блоке сэмплов

  **Форма вызова [`firpfbch_crcf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L16226):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_crcf_synthesizer_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9517](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9517) · [liquid.h:9534](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9534)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5890fdaa517f0052).

<a id="family-dsp-firpfbchr"></a>
### Банк каналов с рациональным отношением частот

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_chans`, `_decim` | Число каналов P и коэффициент децимации M: на шаг обрабатываются M входных и P выходных отсчётов. |
| `_x`, `_y` | Входной буфер из M отсчётов и выходной из P отсчётов. |
| `_m`, `_h`, `_as` | Полудлина прототипа, его коэффициенты либо требуемое подавление в dB. |

- [`audio\dsp\firpfbchr_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L29443)

  Создайте object канализатора передискретизации с рациональной скоростью (firpfbchr), напрямую задав коэффициенты фильтра.

  **Форма вызова [`firpfbchr_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L29443):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbchr_crcf_create(input__chans input__decim input__m input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9633](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9633) · [liquid.h:9695](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9695)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f9f40cfaaa51cdaa).

- [`audio\dsp\firpfbchr_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L29346)

  Создайте object канализатора передискретизации с рациональной скоростью (firpfbchr), задав parameter конструкции фильтра для прототипа Кайзера.

  **Форма вызова [`firpfbchr_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L29346):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbchr_crcf_create_kaiser(input__chans input__decim input__m input__as)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9644](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9644) · [liquid.h:9695](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9695)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_71aa99c2dcca7581).

- [`audio\dsp\firpfbchr_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6584)

  Уничтожить object firpfbchr, освободив внутреннюю memory

  **Форма вызова [`firpfbchr_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6584):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbchr_crcf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9655](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9655) · [liquid.h:9695](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9695)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5e6e951c4308b253).

- [`audio\dsp\firpfbchr_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L16251)

  Выполнить канализатор банка фильтров, записывая сложные выборки основной полосы для каждого канала в выходной array.

  **Форма вызова [`firpfbchr_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L16251):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbchr_crcf_execute(input__q input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9687](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9687) · [liquid.h:9695](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9695)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1b3417ab3583f196).

- [`audio\dsp\firpfbchr_crcf_get_M`](../../docs/core_catalog/bindings/audio.lm2#L6605)

  **Форма вызова [`firpfbchr_crcf_get_M`](../../docs/core_catalog/bindings/audio.lm2#L6605):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbchr_crcf_get_M(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9695](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9695)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_506eff188a99df02).

- [`audio\dsp\firpfbchr_crcf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L6610)

  **Форма вызова [`firpfbchr_crcf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L6610):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbchr_crcf_get_P(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9695](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9695)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_29f0841e33490f72).

- [`audio\dsp\firpfbchr_crcf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L6616)

  Получить коэффициент децимации для канализатора

  **Форма вызова [`firpfbchr_crcf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L6616):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbchr_crcf_get_decim_rate(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9675](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9675) · [liquid.h:9695](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9695)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f43c1c88e2a410bc).

- [`audio\dsp\firpfbchr_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L6622)

  получить полудлину прототипа фильтра канализатора

  **Форма вызова [`firpfbchr_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L6622):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbchr_crcf_get_m(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9678](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9678) · [liquid.h:9695](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9695)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eaaaad35b1e55b72).

- [`audio\dsp\firpfbchr_crcf_get_num_channels`](../../docs/core_catalog/bindings/audio.lm2#L6628)

  Получить количество выходных каналов в канализаторе

  **Форма вызова [`firpfbchr_crcf_get_num_channels`](../../docs/core_catalog/bindings/audio.lm2#L6628):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbchr_crcf_get_num_channels(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9668](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9668) · [liquid.h:9695](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9695)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c89a9276c3afaa62).

- [`audio\dsp\firpfbchr_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6590)

  Вывести внутренние данные object firpfbchr на стандартный вывод

  **Форма вызова [`firpfbchr_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6590):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbchr_crcf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9661](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9661) · [liquid.h:9695](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9695)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_92ec3259b7c0c77b).

- [`audio\dsp\firpfbchr_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L16239)

  Поместите buffer образцов в банк фильтров.

  **Форма вызова [`firpfbchr_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L16239):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbchr_crcf_push(input__q input__x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9681](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9681) · [liquid.h:9695](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9695)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8641921198684b19).

- [`audio\dsp\firpfbchr_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6596)

  Сброс внутреннего состояния и buffer object firpfbchr

  **Форма вызова [`firpfbchr_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6596):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbchr_crcf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:9658](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9658) · [liquid.h:9695](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9695)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_05b599698677029f).

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
