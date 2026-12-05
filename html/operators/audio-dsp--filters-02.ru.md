# Фильтры — 2

Фильтры — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

IIR-фильтр использует обратную связь и сохраняет внутреннее состояние. Варианты SOS представляют его каскадом секций второго порядка; фильтры порядковых статистик выбирают результат из окна отсчётов. Подготовьте объект один раз для последовательной обработки потока.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L5157) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-filters"></a>
## Фильтры

Проектирование фильтров и обработка последовательностей отсчётов.


<a id="family-dsp-iirdecim"></a>
### Децимация с IIR-фильтром

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Один выходной отсчёт требует M входных. В `execute_block` `_n` — число выходных: вход `_n×M`, выход `_n`. |
| `_b`, `_nb`, `_a`, `_na` | Коэффициенты числителя и знаменателя IIR с отдельными длинами `_nb` и `_na`. |
| `_M` | Целочисленный коэффициент изменения частоты. |
| `_ftype` | Тип прототипа; в импульсных фильтрах `_k` — отсчётов на символ, `_m` — задержка в символах, `_beta` — roll-off, `_dt`/`_mu` — дробное смещение отсчёта. |
| `_fc`, `_f0`, `_as`, `_ap` | Частота/полоса нормированы к частоте дискретизации; подавление `_as`/`_As` и неравномерность `_ap` задаются в dB. |

- [`audio\dsp\iirdecim_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47025) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\iirdecim_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L47026) — Создать IIR-дециматор с внешними коэффициентами.
- [`audio\dsp\iirdecim_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L47027) — Создать дециматор с прототипом Butterworth по умолчанию.
- [`audio\dsp\iirdecim_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L47028) — Создать IIR-дециматор по прототипу.
- [`audio\dsp\iirdecim_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47029) — Удалить дециматор и освободить внутреннюю память.
- [`audio\dsp\iirdecim_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47030) — Выполнить децимацию `_M` входных отсчётов.
- [`audio\dsp\iirdecim_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L47031) — Выполнить децимацию блока из `_n*_M` входных отсчётов.
- [`audio\dsp\iirdecim_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L47032) — Вычислить и вернуть групповую задержку объекта.
- [`audio\dsp\iirdecim_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L47033) — Вывести внутренние данные дециматора.
- [`audio\dsp\iirdecim_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47034)
- [`audio\dsp\iirdecim_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47035) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\iirdecim_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L47036) — Создать IIR-дециматор с внешними коэффициентами.
- [`audio\dsp\iirdecim_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L47037) — Создать дециматор с прототипом Butterworth по умолчанию.
- [`audio\dsp\iirdecim_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L47038) — Создать IIR-дециматор по прототипу.
- [`audio\dsp\iirdecim_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47039) — Удалить дециматор и освободить внутреннюю память.
- [`audio\dsp\iirdecim_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47040) — Выполнить децимацию `_M` входных отсчётов.
- [`audio\dsp\iirdecim_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L47041) — Выполнить децимацию блока из `_n*_M` входных отсчётов.
- [`audio\dsp\iirdecim_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L47042) — Вычислить и вернуть групповую задержку объекта.
- [`audio\dsp\iirdecim_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L47043) — Вывести внутренние данные дециматора.
- [`audio\dsp\iirdecim_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47044)
- [`audio\dsp\iirdecim_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47045) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\iirdecim_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L47046) — Создать IIR-дециматор с внешними коэффициентами.
- [`audio\dsp\iirdecim_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L47047) — Создать дециматор с прототипом Butterworth по умолчанию.
- [`audio\dsp\iirdecim_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L47048) — Создать IIR-дециматор по прототипу.
- [`audio\dsp\iirdecim_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47049) — Удалить дециматор и освободить внутреннюю память.
- [`audio\dsp\iirdecim_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47050) — Выполнить децимацию `_M` входных отсчётов.
- [`audio\dsp\iirdecim_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L47051) — Выполнить децимацию блока из `_n*_M` входных отсчётов.
- [`audio\dsp\iirdecim_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L47052) — Вычислить и вернуть групповую задержку объекта.
- [`audio\dsp\iirdecim_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L47053) — Вывести внутренние данные дециматора.
- [`audio\dsp\iirdecim_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47054)


<a id="family-dsp-design"></a>
### Коэффициенты и прототипы фильтров

| Аргументы | Назначение и использование |
| --- | --- |
| `_h`, `_k`, `_m`, `_beta`, `_dt` | Коэффициенты импульсного фильтра; `_k` — отсчётов на символ, `_m` — задержка в символах, `_beta` — roll-off, `_dt` — дробное смещение. |
| `_b`, `_a`, `_n` | Коэффициенты числителя/знаменателя и порядок фильтра. |
| `_zd`, `_pd`, `_kd`, `_zdt`, `_pdt` | Цифровые нули, полюса и усиление до/после преобразования прототипа. |
| `_fc`, `_f0`, `_as`, `_ap` | Частота/полоса нормированы к частоте дискретизации; подавление `_as`/`_As` и неравномерность `_ap` задаются в dB. |
| `_w`, `_zeta`, `_K` | Частота, коэффициент демпфирования и усиление при проектировании контура PLL. |

- [`audio\dsp\iirdes_dzpk2sosf`](../../docs/core_catalog/bindings/audio.lm2#L47055) — Преобразовать дискретные нули, полюса и усиление в секции второго порядка.
- [`audio\dsp\iirdes_dzpk2tff`](../../docs/core_catalog/bindings/audio.lm2#L47056) — Преобразовать дискретные нули, полюса и усиление в передаточную функцию.
- [`audio\dsp\iirdes_dzpk_lp2bp`](../../docs/core_catalog/bindings/audio.lm2#L47057) — Преобразовать цифровой фильтр нижних частот в полосовой в представлении нулей, полюсов и усиления.
- [`audio\dsp\iirdes_dzpk_lp2hp`](../../docs/core_catalog/bindings/audio.lm2#L47058) — Преобразовать цифровой фильтр нижних частот в фильтр верхних частот в представлении нулей, полюсов и усиления.
- [`audio\dsp\iirdes_freqprewarp`](../../docs/core_catalog/bindings/audio.lm2#L47059) — Вычислить коэффициент предварительной коррекции частоты.
- [`audio\dsp\iirdes_isstable`](../../docs/core_catalog/bindings/audio.lm2#L47060) — Проверить устойчивость IIR-фильтра.
- [`audio\dsp\iirdes_pll_active_PI`](../../docs/core_catalog/bindings/audio.lm2#L47061)
- [`audio\dsp\iirdes_pll_active_lag`](../../docs/core_catalog/bindings/audio.lm2#L47062)
- [`audio\dsp\liquid_firdes_arkaiser`](../../docs/core_catalog/bindings/audio.lm2#L47245) — Рассчитать приближённый корневой фильтр Nyquist–Kaiser.
- [`audio\dsp\liquid_firdes_doppler`](../../docs/core_catalog/bindings/audio.lm2#L47246) — Рассчитать FIR-фильтр Doppler.
- [`audio\dsp\liquid_firdes_farcsech`](../../docs/core_catalog/bindings/audio.lm2#L47247) — Рассчитать фильтры Nyquist и root-Nyquist с обращённым ареасекансным профилем.
- [`audio\dsp\liquid_firdes_fexp`](../../docs/core_catalog/bindings/audio.lm2#L47248) — Рассчитать фильтры Nyquist и root-Nyquist с обращённым экспоненциальным профилем.
- [`audio\dsp\liquid_firdes_fsech`](../../docs/core_catalog/bindings/audio.lm2#L47249) — Рассчитать фильтры Nyquist и root-Nyquist с обращённым гиперболическим секансом.
- [`audio\dsp\liquid_firdes_gmskrx`](../../docs/core_catalog/bindings/audio.lm2#L47250)
- [`audio\dsp\liquid_firdes_gmsktx`](../../docs/core_catalog/bindings/audio.lm2#L47251) — Рассчитать передающий и приёмный фильтры GMSK.
- [`audio\dsp\liquid_firdes_hM3`](../../docs/core_catalog/bindings/audio.lm2#L47252) — Рассчитать корневой фильтр Nyquist harris–Moerder.
- [`audio\dsp\liquid_firdes_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L47253) — Рассчитать FIR-фильтр с окном Kaiser.
- [`audio\dsp\liquid_firdes_notch`](../../docs/core_catalog/bindings/audio.lm2#L47254) — Рассчитать режекторный FIR-фильтр.
- [`audio\dsp\liquid_firdes_prototype`](../../docs/core_catalog/bindings/audio.lm2#L47255) — Рассчитать фильтр Nyquist или корневой фильтр Nyquist по прототипу.
- [`audio\dsp\liquid_firdes_rcos`](../../docs/core_catalog/bindings/audio.lm2#L47256) — Рассчитать фильтр Nyquist с приподнятым косинусом.
- [`audio\dsp\liquid_firdes_rfarcsech`](../../docs/core_catalog/bindings/audio.lm2#L47257)
- [`audio\dsp\liquid_firdes_rfexp`](../../docs/core_catalog/bindings/audio.lm2#L47258)
- [`audio\dsp\liquid_firdes_rfsech`](../../docs/core_catalog/bindings/audio.lm2#L47259)
- [`audio\dsp\liquid_firdes_rkaiser`](../../docs/core_catalog/bindings/audio.lm2#L47260) — Рассчитать корневой фильтр Nyquist–Kaiser.
- [`audio\dsp\liquid_firdes_rrcos`](../../docs/core_catalog/bindings/audio.lm2#L47261) — Рассчитать корневой фильтр Nyquist с приподнятым косинусом.
- [`audio\dsp\liquid_firdes_windowf`](../../docs/core_catalog/bindings/audio.lm2#L47262) — Рассчитать FIR-фильтр общим оконным методом.
- [`audio\dsp\liquid_firdespm_halfband_as`](../../docs/core_catalog/bindings/audio.lm2#L47263) — Рассчитать полуполосный фильтр Parks–McClellan по длине и подавлению в полосе задерживания.
- [`audio\dsp\liquid_firdespm_halfband_ft`](../../docs/core_catalog/bindings/audio.lm2#L47264) — Рассчитать полуполосный фильтр Parks–McClellan по длине и ширине переходной полосы.
- [`audio\dsp\liquid_iirdes`](../../docs/core_catalog/bindings/audio.lm2#L47279) — Рассчитать IIR-фильтр по шаблону.


<a id="family-dsp-iirfilt"></a>
### IIR-фильтры

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Входные `_x` и выходные `_y` отсчёты; блочные формы обрабатывают `_n` элементов. |
| `_b`, `_nb`, `_a`, `_na` | Массивы feed-forward/feed-back коэффициентов и их отдельные длины. |
| `_order`, `_ftype`, `_btype`, `_format` | Порядок, тип прототипа/полосы и представление коэффициентов IIR. |
| `_fc`, `_f0`, `_as`, `_ap` | Частота/полоса нормированы к частоте дискретизации; подавление `_as`/`_As` и неравномерность `_ap` задаются в dB. |
| `_scale` | Множитель выходных отсчётов: значение для `set_scale`, место для результата `get_scale`. |
| `_w`, `_zeta`, `_K`, `_alpha` | Параметры PLL либо коэффициент DC-blocker согласно конструктору. |

- [`audio\dsp\iirfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47063) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\iirfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L47064) — Создать IIR-фильтр с внешними коэффициентами.
- [`audio\dsp\iirfilt_cccf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L47065) — Создать фильтр подавления постоянной составляющей первого порядка: `H(z) = (1 - z⁻¹)/(1 - (1-α)z⁻¹)`.
- [`audio\dsp\iirfilt_cccf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L47066) — Создать дифференцирующий фильтр восьмого порядка.
- [`audio\dsp\iirfilt_cccf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L47067) — Создать интегрирующий фильтр восьмого порядка.
- [`audio\dsp\iirfilt_cccf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L47068) — Создать простой IIR-фильтр нижних частот Butterworth.
- [`audio\dsp\iirfilt_cccf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L47069) — Создать фильтр интегрирующей петли фазовой синхронизации второго порядка с активным запаздыванием.
- [`audio\dsp\iirfilt_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L47070) — Создать IIR-фильтр по шаблону проектирования.
- [`audio\dsp\iirfilt_cccf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L47071) — Создать IIR-фильтр из секций второго порядка с внешними коэффициентами.
- [`audio\dsp\iirfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47072) — Удалить IIR-фильтр и освободить всю внутреннюю память.
- [`audio\dsp\iirfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47073) — Вычислить выход фильтра по одному входному отсчёту.
- [`audio\dsp\iirfilt_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L47074) — Обработать блок отсчётов; входной и выходной буферы могут совпадать.
- [`audio\dsp\iirfilt_cccf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L47075) — Вычислить комплексную частотную характеристику фильтра.
- [`audio\dsp\iirfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L47076)
- [`audio\dsp\iirfilt_cccf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L47077) — Вычислить спектральную плотность мощности фильтра в децибелах.
- [`audio\dsp\iirfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L47078) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\iirfilt_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L47079) — Вычислить и вернуть групповую задержку фильтра.
- [`audio\dsp\iirfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L47080) — Вывести свойства IIR-фильтра в `stdout`.
- [`audio\dsp\iirfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47081) — Сбросить внутреннее состояние IIR-фильтра.
- [`audio\dsp\iirfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L47082) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\iirfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47083) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\iirfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L47084) — Создать IIR-фильтр с внешними коэффициентами.
- [`audio\dsp\iirfilt_crcf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L47085) — Создать фильтр подавления постоянной составляющей первого порядка: `H(z) = (1 - z⁻¹)/(1 - (1-α)z⁻¹)`.
- [`audio\dsp\iirfilt_crcf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L47086) — Создать дифференцирующий фильтр восьмого порядка.
- [`audio\dsp\iirfilt_crcf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L47087) — Создать интегрирующий фильтр восьмого порядка.
- [`audio\dsp\iirfilt_crcf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L47088) — Создать простой IIR-фильтр нижних частот Butterworth.
- [`audio\dsp\iirfilt_crcf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L47089) — Создать фильтр интегрирующей петли фазовой синхронизации второго порядка с активным запаздыванием.
- [`audio\dsp\iirfilt_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L47090) — Создать IIR-фильтр по шаблону проектирования.
- [`audio\dsp\iirfilt_crcf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L47091) — Создать IIR-фильтр из секций второго порядка с внешними коэффициентами.
- [`audio\dsp\iirfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47092) — Удалить IIR-фильтр и освободить всю внутреннюю память.
- [`audio\dsp\iirfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47093) — Вычислить выход фильтра по одному входному отсчёту.
- [`audio\dsp\iirfilt_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L47094) — Обработать блок отсчётов; входной и выходной буферы могут совпадать.
- [`audio\dsp\iirfilt_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L47095) — Вычислить комплексную частотную характеристику фильтра.
- [`audio\dsp\iirfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L47096)
- [`audio\dsp\iirfilt_crcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L47097) — Вычислить спектральную плотность мощности фильтра в децибелах.
- [`audio\dsp\iirfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L47098) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\iirfilt_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L47099) — Вычислить и вернуть групповую задержку фильтра.
- [`audio\dsp\iirfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L47100) — Вывести свойства IIR-фильтра в `stdout`.
- [`audio\dsp\iirfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47101) — Сбросить внутреннее состояние IIR-фильтра.
- [`audio\dsp\iirfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L47102) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\iirfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47103) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\iirfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L47104) — Создать IIR-фильтр с внешними коэффициентами.
- [`audio\dsp\iirfilt_rrrf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L47105) — Создать фильтр подавления постоянной составляющей первого порядка: `H(z) = (1 - z⁻¹)/(1 - (1-α)z⁻¹)`.
- [`audio\dsp\iirfilt_rrrf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L47106) — Создать дифференцирующий фильтр восьмого порядка.
- [`audio\dsp\iirfilt_rrrf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L47107) — Создать интегрирующий фильтр восьмого порядка.
- [`audio\dsp\iirfilt_rrrf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L47108) — Создать простой IIR-фильтр нижних частот Butterworth.
- [`audio\dsp\iirfilt_rrrf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L47109) — Создать фильтр интегрирующей петли фазовой синхронизации второго порядка с активным запаздыванием.
- [`audio\dsp\iirfilt_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L47110) — Создать IIR-фильтр по шаблону проектирования.
- [`audio\dsp\iirfilt_rrrf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L47111) — Создать IIR-фильтр из секций второго порядка с внешними коэффициентами.
- [`audio\dsp\iirfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47112) — Удалить IIR-фильтр и освободить всю внутреннюю память.
- [`audio\dsp\iirfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47113) — Вычислить выход фильтра по одному входному отсчёту.
- [`audio\dsp\iirfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L47114) — Обработать блок отсчётов; входной и выходной буферы могут совпадать.
- [`audio\dsp\iirfilt_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L47115) — Вычислить комплексную частотную характеристику фильтра.
- [`audio\dsp\iirfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L47116)
- [`audio\dsp\iirfilt_rrrf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L47117) — Вычислить спектральную плотность мощности фильтра в децибелах.
- [`audio\dsp\iirfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L47118) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\iirfilt_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L47119) — Вычислить и вернуть групповую задержку фильтра.
- [`audio\dsp\iirfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L47120) — Вывести свойства IIR-фильтра в `stdout`.
- [`audio\dsp\iirfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47121) — Сбросить внутреннее состояние IIR-фильтра.
- [`audio\dsp\iirfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L47122) — Задать масштаб выходных данных фильтра.


<a id="family-dsp-iirfiltsos"></a>
### Секции второго порядка

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_b`, `_a` | Три коэффициента числителя и три знаменателя секции второго порядка. |
| `_x`, `_y` | Один входной отсчёт и место для одного выходного. |
| `_fc` | Нормированная частота для вычисления групповой задержки. |

- [`audio\dsp\iirfiltsos_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47123) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\iirfiltsos_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L47124) — Создать IIR-фильтр второго порядка.
- [`audio\dsp\iirfiltsos_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47125) — Удалить IIR-секцию второго порядка и освободить всю внутреннюю память.
- [`audio\dsp\iirfiltsos_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47126)
- [`audio\dsp\iirfiltsos_cccf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L47127) — Вычислить выход фильтра прямой формой I.
- [`audio\dsp\iirfiltsos_cccf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L47128) — Вычислить выход фильтра прямой формой II.
- [`audio\dsp\iirfiltsos_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L47129) — Вычислить и вернуть групповую задержку фильтра.
- [`audio\dsp\iirfiltsos_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L47130) — Вывести свойства IIR-секции второго порядка в `stdout`.
- [`audio\dsp\iirfiltsos_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47131) — Сбросить внутреннее состояние IIR-секции второго порядка.
- [`audio\dsp\iirfiltsos_cccf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L47132) — Явно задать коэффициенты IIR-фильтра второго порядка.
- [`audio\dsp\iirfiltsos_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47133) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\iirfiltsos_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L47134) — Создать IIR-фильтр второго порядка.
- [`audio\dsp\iirfiltsos_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47135) — Удалить IIR-секцию второго порядка и освободить всю внутреннюю память.
- [`audio\dsp\iirfiltsos_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47136)
- [`audio\dsp\iirfiltsos_crcf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L47137) — Вычислить выход фильтра прямой формой I.
- [`audio\dsp\iirfiltsos_crcf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L47138) — Вычислить выход фильтра прямой формой II.
- [`audio\dsp\iirfiltsos_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L47139) — Вычислить и вернуть групповую задержку фильтра.
- [`audio\dsp\iirfiltsos_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L47140) — Вывести свойства IIR-секции второго порядка в `stdout`.
- [`audio\dsp\iirfiltsos_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47141) — Сбросить внутреннее состояние IIR-секции второго порядка.
- [`audio\dsp\iirfiltsos_crcf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L47142) — Явно задать коэффициенты IIR-фильтра второго порядка.
- [`audio\dsp\iirfiltsos_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47143) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\iirfiltsos_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L47144) — Создать IIR-фильтр второго порядка.
- [`audio\dsp\iirfiltsos_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47145) — Удалить IIR-секцию второго порядка и освободить всю внутреннюю память.
- [`audio\dsp\iirfiltsos_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47146)
- [`audio\dsp\iirfiltsos_rrrf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L47147) — Вычислить выход фильтра прямой формой I.
- [`audio\dsp\iirfiltsos_rrrf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L47148) — Вычислить выход фильтра прямой формой II.
- [`audio\dsp\iirfiltsos_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L47149) — Вычислить и вернуть групповую задержку фильтра.
- [`audio\dsp\iirfiltsos_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L47150) — Вывести свойства IIR-секции второго порядка в `stdout`.
- [`audio\dsp\iirfiltsos_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47151) — Сбросить внутреннее состояние IIR-секции второго порядка.
- [`audio\dsp\iirfiltsos_rrrf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L47152) — Явно задать коэффициенты IIR-фильтра второго порядка.


<a id="family-dsp-hilbert"></a>
### Преобразование Hilbert

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Hilbert-decimator: `2×_n` вещественных входных отсчётов → `_n` комплексных. Interpolator: `_n` комплексных → `2×_n` вещественных. |
| `_ftype`, `_as`, `_ap` | Полудлина FIR либо тип IIR-прототипа; подавление/неравномерность задаются в dB. |

- [`audio\dsp\iirhilbf_c2r_execute`](../../docs/core_catalog/bindings/audio.lm2#L47153) — Выполнить преобразование Hilbert из комплексного сигнала в вещественный.
- [`audio\dsp\iirhilbf_c2r_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L47154) — Преобразовать блок отсчётов Hilbert из комплексных в вещественные.
- [`audio\dsp\iirhilbf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47155) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\iirhilbf_create`](../../docs/core_catalog/bindings/audio.lm2#L47156) — Создать `iirhilb` с заданными типом, порядком и затуханием в полосах пропускания и задерживания.
- [`audio\dsp\iirhilbf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L47157) — Создать `iirhilb` с заданным порядком фильтра и остальными параметрами по умолчанию.
- [`audio\dsp\iirhilbf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L47158) — Выполнить преобразование Hilbert с децимацией из вещественного сигнала в комплексный.
- [`audio\dsp\iirhilbf_decim_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L47159) — Выполнить преобразование Hilbert с децимацией блока вещественных отсчётов в комплексные.
- [`audio\dsp\iirhilbf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47160) — Удалить FIR-преобразователь Hilbert и освободить все внутренние объекты и память.
- [`audio\dsp\iirhilbf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L47161) — Выполнить интерполяцию Hilbert: из одного комплексного отсчёта получить два вещественных.
- [`audio\dsp\iirhilbf_interp_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L47162) — Выполнить преобразование Hilbert с интерполяцией блока комплексных отсчётов в вещественные.
- [`audio\dsp\iirhilbf_print`](../../docs/core_catalog/bindings/audio.lm2#L47163) — Вывести внутренние данные IIR-преобразователя Hilbert в `stdout`.
- [`audio\dsp\iirhilbf_r2c_execute`](../../docs/core_catalog/bindings/audio.lm2#L47164) — Выполнить преобразование Hilbert из вещественного сигнала в комплексный.
- [`audio\dsp\iirhilbf_r2c_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L47165) — Преобразовать блок отсчётов Hilbert из вещественных в комплексные.
- [`audio\dsp\iirhilbf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47166) — Сбросить внутреннее состояние IIR-преобразователя Hilbert.


<a id="family-dsp-iirinterp"></a>
### Интерполяция с IIR-фильтром

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Один входной отсчёт даёт M выходных. В `execute_block` вход имеет `_n` элементов, выход — `_n×M`. |
| `_b`, `_nb`, `_a`, `_na` | Коэффициенты числителя и знаменателя IIR с отдельными длинами `_nb` и `_na`. |
| `_M` | Целочисленный коэффициент изменения частоты. |
| `_ftype` | Тип прототипа; в импульсных фильтрах `_k` — отсчётов на символ, `_m` — задержка в символах, `_beta` — roll-off, `_dt`/`_mu` — дробное смещение отсчёта. |
| `_fc`, `_f0`, `_as`, `_ap` | Частота/полоса нормированы к частоте дискретизации; подавление `_as`/`_As` и неравномерность `_ap` задаются в dB. |

- [`audio\dsp\iirinterp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47167) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\iirinterp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L47168) — Создать IIR-интерполятор с внешними коэффициентами.
- [`audio\dsp\iirinterp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L47169) — Создать интерполятор с прототипом Butterworth по умолчанию.
- [`audio\dsp\iirinterp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L47170) — Создать IIR-интерполятор по прототипу.
- [`audio\dsp\iirinterp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47171) — Удалить интерполятор и освободить внутреннюю память.
- [`audio\dsp\iirinterp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47172) — По одному входному отсчёту получить `M` выходных, где `M` — коэффициент интерполяции.
- [`audio\dsp\iirinterp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L47173) — Интерполировать блок входных отсчётов.
- [`audio\dsp\iirinterp_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L47174) — Вычислить и вернуть групповую задержку объекта.
- [`audio\dsp\iirinterp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L47175) — Вывести внутренние данные интерполятора в `stdout`.
- [`audio\dsp\iirinterp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47176)
- [`audio\dsp\iirinterp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47177) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\iirinterp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L47178) — Создать IIR-интерполятор с внешними коэффициентами.
- [`audio\dsp\iirinterp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L47179) — Создать интерполятор с прототипом Butterworth по умолчанию.
- [`audio\dsp\iirinterp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L47180) — Создать IIR-интерполятор по прототипу.
- [`audio\dsp\iirinterp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47181) — Удалить интерполятор и освободить внутреннюю память.
- [`audio\dsp\iirinterp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47182) — По одному входному отсчёту получить `M` выходных, где `M` — коэффициент интерполяции.
- [`audio\dsp\iirinterp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L47183) — Интерполировать блок входных отсчётов.
- [`audio\dsp\iirinterp_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L47184) — Вычислить и вернуть групповую задержку объекта.
- [`audio\dsp\iirinterp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L47185) — Вывести внутренние данные интерполятора в `stdout`.
- [`audio\dsp\iirinterp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47186)
- [`audio\dsp\iirinterp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47187) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\iirinterp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L47188) — Создать IIR-интерполятор с внешними коэффициентами.
- [`audio\dsp\iirinterp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L47189) — Создать интерполятор с прототипом Butterworth по умолчанию.
- [`audio\dsp\iirinterp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L47190) — Создать IIR-интерполятор по прототипу.
- [`audio\dsp\iirinterp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47191) — Удалить интерполятор и освободить внутреннюю память.
- [`audio\dsp\iirinterp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47192) — По одному входному отсчёту получить `M` выходных, где `M` — коэффициент интерполяции.
- [`audio\dsp\iirinterp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L47193) — Интерполировать блок входных отсчётов.
- [`audio\dsp\iirinterp_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L47194) — Вычислить и вернуть групповую задержку объекта.
- [`audio\dsp\iirinterp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L47195) — Вывести внутренние данные интерполятора в `stdout`.
- [`audio\dsp\iirinterp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47196)


<a id="family-dsp-filter-analysis"></a>
### Характеристики фильтра

| Аргументы | Назначение и использование |
| --- | --- |
| `_h`, `_h_len` | Коэффициенты фильтра и число коэффициентов. |
| `_g`, `_g_len`, `_lag` | Второй фильтр и его длина для корреляции; `_lag` — сдвиг в отсчётах. |
| `_fc`, `_H`, `_nfft` | Нормированная частота, место для комплексного отклика и размер FFT при оценке характеристик. |
| `_rms`, `_max` | Выходные RMS и максимальное значение характеристики, вычисляемой выбранной функцией. |

- [`audio\dsp\liquid_filter_autocorr`](../../docs/core_catalog/bindings/audio.lm2#L47241)
- [`audio\dsp\liquid_filter_crosscorr`](../../docs/core_catalog/bindings/audio.lm2#L47242)
- [`audio\dsp\liquid_filter_energy`](../../docs/core_catalog/bindings/audio.lm2#L47243) — Вычислить относительную энергию вне полосы.
- [`audio\dsp\liquid_filter_isi`](../../docs/core_catalog/bindings/audio.lm2#L47244)
- [`audio\dsp\liquid_freqrespcf`](../../docs/core_catalog/bindings/audio.lm2#L47266) — Получить частотную характеристику на заданной частоте по комплексным коэффициентам фильтра.
- [`audio\dsp\liquid_freqrespf`](../../docs/core_catalog/bindings/audio.lm2#L47267) — Получить частотную характеристику на заданной частоте по вещественным коэффициентам фильтра.
- [`audio\dsp\liquid_levinson`](../../docs/core_catalog/bindings/audio.lm2#L47289) — Решить уравнения Yule–Walker рекурсией Levinson–Durbin для симметричной автокорреляции.
- [`audio\dsp\liquid_lpc`](../../docs/core_catalog/bindings/audio.lm2#L47320) — Вычислить коэффициенты линейного предсказания для входного сигнала `_x`.


<a id="family-dsp-ordfilt"></a>
### Порядковые статистики

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_n`, `_k`, `_m` | Длина окна и ранг выбираемого элемента; конкретный конструктор задаёт окно `_n` или `2×_m+1`. |
| `_x`, `_y`, `_n` | Входные `_x` и выходные `_y` отсчёты; блочные формы обрабатывают `_n` элементов. |

- [`audio\dsp\ordfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47730) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\ordfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L47731) — Создать фильтр порядковой статистики с заданными размером буфера и индексом выбираемого отсчёта.
- [`audio\dsp\ordfilt_rrrf_create_medfilt`](../../docs/core_catalog/bindings/audio.lm2#L47732) — Создать медианный фильтр с заданной полудлиной буфера.
- [`audio\dsp\ordfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47733) — Удалить фильтр и освободить всю внутреннюю память.
- [`audio\dsp\ordfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47734) — Выполнить фильтрацию внутреннего буфера.
- [`audio\dsp\ordfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L47735) — Обработать блок отсчётов; допускается совпадение входного и выходного массивов `_x` и `_y`.
- [`audio\dsp\ordfilt_rrrf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L47736) — Обработать один отсчёт фильтром; эквивалентно `push()` и `execute()`.
- [`audio\dsp\ordfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L47737) — Вывести сведения о фильтре в `stdout`.
- [`audio\dsp\ordfilt_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L47738) — Добавить отсчёт во внутренний буфер фильтра.
- [`audio\dsp\ordfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47739) — Сбросить внутренний буфер фильтра.
- [`audio\dsp\ordfilt_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L47740) — Записать блок отсчётов во внутренний буфер объекта.


<a id="family-dsp-resamp2"></a>
### Изменение частоты в два раза

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y0`, `_y1` | Два входных отсчёта `_x` и два выхода банка: низкочастотный `_y0` и высокочастотный `_y1`. |

- [`audio\dsp\resamp2_cccf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L47967) — Обработать один отсчёт `x` полуполосным фильтром: `y₀` — выход нижних частот, `y₁` — верхних.
- [`audio\dsp\resamp2_crcf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L47981) — Обработать один отсчёт `x` полуполосным фильтром: `y₀` — выход нижних частот, `y₁` — верхних.
- [`audio\dsp\resamp2_rrrf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L47995) — Обработать один отсчёт `x` полуполосным фильтром: `y₀` — выход нижних частот, `y₁` — верхних.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
