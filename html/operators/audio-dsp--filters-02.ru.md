# Фильтры — 2

Фильтры — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

IIR-фильтр использует обратную связь и сохраняет внутреннее состояние. Варианты SOS представляют его каскадом секций второго порядка; фильтры порядковых статистик выбирают результат из окна отсчётов. Подготовьте объект один раз для последовательной обработки потока.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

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

- [`audio\dsp\iirdecim_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34192) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\iirdecim_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34204) — Создать IIR-дециматор с внешними коэффициентами.
- [`audio\dsp\iirdecim_cccf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34220) — Создать дециматор с прототипом Butterworth по умолчанию.
- [`audio\dsp\iirdecim_cccf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34233) — Создать IIR-дециматор по прототипу.
- [`audio\dsp\iirdecim_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34253) — Удалить дециматор и освободить внутреннюю память.
- [`audio\dsp\iirdecim_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34265) — Выполнить децимацию `_M` входных отсчётов.
- [`audio\dsp\iirdecim_cccf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34279) — Выполнить децимацию блока из `_n*_M` входных отсчётов.
- [`audio\dsp\iirdecim_cccf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34294) — Вычислить и вернуть групповую задержку объекта.
- [`audio\dsp\iirdecim_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34307) — Вывести внутренние данные дециматора.
- [`audio\dsp\iirdecim_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34319)
- [`audio\dsp\iirdecim_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34331) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\iirdecim_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34343) — Создать IIR-дециматор с внешними коэффициентами.
- [`audio\dsp\iirdecim_crcf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34359) — Создать дециматор с прототипом Butterworth по умолчанию.
- [`audio\dsp\iirdecim_crcf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34372) — Создать IIR-дециматор по прототипу.
- [`audio\dsp\iirdecim_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34392) — Удалить дециматор и освободить внутреннюю память.
- [`audio\dsp\iirdecim_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34404) — Выполнить децимацию `_M` входных отсчётов.
- [`audio\dsp\iirdecim_crcf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34418) — Выполнить децимацию блока из `_n*_M` входных отсчётов.
- [`audio\dsp\iirdecim_crcf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34433) — Вычислить и вернуть групповую задержку объекта.
- [`audio\dsp\iirdecim_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34446) — Вывести внутренние данные дециматора.
- [`audio\dsp\iirdecim_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34458)
- [`audio\dsp\iirdecim_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34470) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\iirdecim_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34482) — Создать IIR-дециматор с внешними коэффициентами.
- [`audio\dsp\iirdecim_rrrf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34498) — Создать дециматор с прототипом Butterworth по умолчанию.
- [`audio\dsp\iirdecim_rrrf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34511) — Создать IIR-дециматор по прототипу.
- [`audio\dsp\iirdecim_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34531) — Удалить дециматор и освободить внутреннюю память.
- [`audio\dsp\iirdecim_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34543) — Выполнить децимацию `_M` входных отсчётов.
- [`audio\dsp\iirdecim_rrrf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34557) — Выполнить децимацию блока из `_n*_M` входных отсчётов.
- [`audio\dsp\iirdecim_rrrf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34572) — Вычислить и вернуть групповую задержку объекта.
- [`audio\dsp\iirdecim_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34585) — Вывести внутренние данные дециматора.
- [`audio\dsp\iirdecim_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34597)


<a id="family-dsp-design"></a>
### Коэффициенты и прототипы фильтров

| Аргументы | Назначение и использование |
| --- | --- |
| `_h`, `_k`, `_m`, `_beta`, `_dt` | Коэффициенты импульсного фильтра; `_k` — отсчётов на символ, `_m` — задержка в символах, `_beta` — roll-off, `_dt` — дробное смещение. |
| `_b`, `_a`, `_n` | Коэффициенты числителя/знаменателя и порядок фильтра. |
| `_zd`, `_pd`, `_kd`, `_zdt`, `_pdt` | Цифровые нули, полюса и усиление до/после преобразования прототипа. |
| `_fc`, `_f0`, `_as`, `_ap` | Частота/полоса нормированы к частоте дискретизации; подавление `_as`/`_As` и неравномерность `_ap` задаются в dB. |
| `_w`, `_zeta`, `_K` | Частота, коэффициент демпфирования и усиление при проектировании контура PLL. |

- [`audio\dsp\iirdes_dzpk2sosf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34609) — Преобразовать дискретные нули, полюса и усиление в секции второго порядка.
- [`audio\dsp\iirdes_dzpk2tff`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34626) — Преобразовать дискретные нули, полюса и усиление в передаточную функцию.
- [`audio\dsp\iirdes_dzpk_lp2bp`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34643) — Преобразовать цифровой фильтр нижних частот в полосовой в представлении нулей, полюсов и усиления.
- [`audio\dsp\iirdes_dzpk_lp2hp`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34660) — Преобразовать цифровой фильтр нижних частот в фильтр верхних частот в представлении нулей, полюсов и усиления.
- [`audio\dsp\iirdes_freqprewarp`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34676) — Вычислить коэффициент предварительной коррекции частоты.
- [`audio\dsp\iirdes_isstable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34690) — Проверить устойчивость IIR-фильтра.
- [`audio\dsp\iirdes_pll_active_PI`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34704)
- [`audio\dsp\iirdes_pll_active_lag`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34720)
- [`audio\dsp\liquid_firdes_arkaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37151) — Рассчитать приближённый корневой фильтр Nyquist–Kaiser.
- [`audio\dsp\liquid_firdes_doppler`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37167) — Рассчитать FIR-фильтр Doppler.
- [`audio\dsp\liquid_firdes_farcsech`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37183) — Рассчитать фильтры Nyquist и root-Nyquist с обращённым ареасекансным профилем.
- [`audio\dsp\liquid_firdes_fexp`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37199) — Рассчитать фильтры Nyquist и root-Nyquist с обращённым экспоненциальным профилем.
- [`audio\dsp\liquid_firdes_fsech`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37215) — Рассчитать фильтры Nyquist и root-Nyquist с обращённым гиперболическим секансом.
- [`audio\dsp\liquid_firdes_gmskrx`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37231)
- [`audio\dsp\liquid_firdes_gmsktx`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37247) — Рассчитать передающий и приёмный фильтры GMSK.
- [`audio\dsp\liquid_firdes_hM3`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37263) — Рассчитать корневой фильтр Nyquist harris–Moerder.
- [`audio\dsp\liquid_firdes_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37279) — Рассчитать FIR-фильтр с окном Kaiser.
- [`audio\dsp\liquid_firdes_notch`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37295) — Рассчитать режекторный FIR-фильтр.
- [`audio\dsp\liquid_firdes_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37310) — Рассчитать фильтр Nyquist или корневой фильтр Nyquist по прототипу.
- [`audio\dsp\liquid_firdes_rcos`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37327) — Рассчитать фильтр Nyquist с приподнятым косинусом.
- [`audio\dsp\liquid_firdes_rfarcsech`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37343)
- [`audio\dsp\liquid_firdes_rfexp`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37359)
- [`audio\dsp\liquid_firdes_rfsech`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37375)
- [`audio\dsp\liquid_firdes_rkaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37391) — Рассчитать корневой фильтр Nyquist–Kaiser.
- [`audio\dsp\liquid_firdes_rrcos`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37407) — Рассчитать корневой фильтр Nyquist с приподнятым косинусом.
- [`audio\dsp\liquid_firdes_windowf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37423) — Рассчитать FIR-фильтр общим оконным методом.
- [`audio\dsp\liquid_firdespm_halfband_as`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37439) — Рассчитать полуполосный фильтр Parks–McClellan по длине и подавлению в полосе задерживания.
- [`audio\dsp\liquid_firdespm_halfband_ft`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37453) — Рассчитать полуполосный фильтр Parks–McClellan по длине и ширине переходной полосы.
- [`audio\dsp\liquid_iirdes`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37647) — Рассчитать IIR-фильтр по шаблону.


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

- [`audio\dsp\iirfilt_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34736) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\iirfilt_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34748) — Создать IIR-фильтр с внешними коэффициентами.
- [`audio\dsp\iirfilt_cccf_create_dc_blocker`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34763) — Создать фильтр подавления постоянной составляющей первого порядка: `H(z) = (1 - z⁻¹)/(1 - (1-α)z⁻¹)`.
- [`audio\dsp\iirfilt_cccf_create_differentiator`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34775) — Создать дифференцирующий фильтр восьмого порядка.
- [`audio\dsp\iirfilt_cccf_create_integrator`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34786) — Создать интегрирующий фильтр восьмого порядка.
- [`audio\dsp\iirfilt_cccf_create_lowpass`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34797) — Создать простой IIR-фильтр нижних частот Butterworth.
- [`audio\dsp\iirfilt_cccf_create_pll`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34810) — Создать фильтр интегрирующей петли фазовой синхронизации второго порядка с активным запаздыванием.
- [`audio\dsp\iirfilt_cccf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34824) — Создать IIR-фильтр по шаблону проектирования.
- [`audio\dsp\iirfilt_cccf_create_sos`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34843) — Создать IIR-фильтр из секций второго порядка с внешними коэффициентами.
- [`audio\dsp\iirfilt_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34857) — Удалить IIR-фильтр и освободить всю внутреннюю память.
- [`audio\dsp\iirfilt_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34869) — Вычислить выход фильтра по одному входному отсчёту.
- [`audio\dsp\iirfilt_cccf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34883) — Обработать блок отсчётов; входной и выходной буферы могут совпадать.
- [`audio\dsp\iirfilt_cccf_freqresponse`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34898) — Вычислить комплексную частотную характеристику фильтра.
- [`audio\dsp\iirfilt_cccf_get_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34912)
- [`audio\dsp\iirfilt_cccf_get_psd`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34924) — Вычислить спектральную плотность мощности фильтра в децибелах.
- [`audio\dsp\iirfilt_cccf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34937) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\iirfilt_cccf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34950) — Вычислить и вернуть групповую задержку фильтра.
- [`audio\dsp\iirfilt_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34963) — Вывести свойства IIR-фильтра в `stdout`.
- [`audio\dsp\iirfilt_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34975) — Сбросить внутреннее состояние IIR-фильтра.
- [`audio\dsp\iirfilt_cccf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34987) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\iirfilt_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35000) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\iirfilt_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35012) — Создать IIR-фильтр с внешними коэффициентами.
- [`audio\dsp\iirfilt_crcf_create_dc_blocker`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35027) — Создать фильтр подавления постоянной составляющей первого порядка: `H(z) = (1 - z⁻¹)/(1 - (1-α)z⁻¹)`.
- [`audio\dsp\iirfilt_crcf_create_differentiator`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35039) — Создать дифференцирующий фильтр восьмого порядка.
- [`audio\dsp\iirfilt_crcf_create_integrator`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35050) — Создать интегрирующий фильтр восьмого порядка.
- [`audio\dsp\iirfilt_crcf_create_lowpass`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35061) — Создать простой IIR-фильтр нижних частот Butterworth.
- [`audio\dsp\iirfilt_crcf_create_pll`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35074) — Создать фильтр интегрирующей петли фазовой синхронизации второго порядка с активным запаздыванием.
- [`audio\dsp\iirfilt_crcf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35088) — Создать IIR-фильтр по шаблону проектирования.
- [`audio\dsp\iirfilt_crcf_create_sos`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35107) — Создать IIR-фильтр из секций второго порядка с внешними коэффициентами.
- [`audio\dsp\iirfilt_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35121) — Удалить IIR-фильтр и освободить всю внутреннюю память.
- [`audio\dsp\iirfilt_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35133) — Вычислить выход фильтра по одному входному отсчёту.
- [`audio\dsp\iirfilt_crcf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35147) — Обработать блок отсчётов; входной и выходной буферы могут совпадать.
- [`audio\dsp\iirfilt_crcf_freqresponse`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35162) — Вычислить комплексную частотную характеристику фильтра.
- [`audio\dsp\iirfilt_crcf_get_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35176)
- [`audio\dsp\iirfilt_crcf_get_psd`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35188) — Вычислить спектральную плотность мощности фильтра в децибелах.
- [`audio\dsp\iirfilt_crcf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35201) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\iirfilt_crcf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35214) — Вычислить и вернуть групповую задержку фильтра.
- [`audio\dsp\iirfilt_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35227) — Вывести свойства IIR-фильтра в `stdout`.
- [`audio\dsp\iirfilt_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35239) — Сбросить внутреннее состояние IIR-фильтра.
- [`audio\dsp\iirfilt_crcf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35251) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\iirfilt_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35264) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\iirfilt_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35276) — Создать IIR-фильтр с внешними коэффициентами.
- [`audio\dsp\iirfilt_rrrf_create_dc_blocker`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35291) — Создать фильтр подавления постоянной составляющей первого порядка: `H(z) = (1 - z⁻¹)/(1 - (1-α)z⁻¹)`.
- [`audio\dsp\iirfilt_rrrf_create_differentiator`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35303) — Создать дифференцирующий фильтр восьмого порядка.
- [`audio\dsp\iirfilt_rrrf_create_integrator`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35314) — Создать интегрирующий фильтр восьмого порядка.
- [`audio\dsp\iirfilt_rrrf_create_lowpass`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35325) — Создать простой IIR-фильтр нижних частот Butterworth.
- [`audio\dsp\iirfilt_rrrf_create_pll`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35338) — Создать фильтр интегрирующей петли фазовой синхронизации второго порядка с активным запаздыванием.
- [`audio\dsp\iirfilt_rrrf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35352) — Создать IIR-фильтр по шаблону проектирования.
- [`audio\dsp\iirfilt_rrrf_create_sos`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35371) — Создать IIR-фильтр из секций второго порядка с внешними коэффициентами.
- [`audio\dsp\iirfilt_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35385) — Удалить IIR-фильтр и освободить всю внутреннюю память.
- [`audio\dsp\iirfilt_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35397) — Вычислить выход фильтра по одному входному отсчёту.
- [`audio\dsp\iirfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35411) — Обработать блок отсчётов; входной и выходной буферы могут совпадать.
- [`audio\dsp\iirfilt_rrrf_freqresponse`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35426) — Вычислить комплексную частотную характеристику фильтра.
- [`audio\dsp\iirfilt_rrrf_get_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35440)
- [`audio\dsp\iirfilt_rrrf_get_psd`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35452) — Вычислить спектральную плотность мощности фильтра в децибелах.
- [`audio\dsp\iirfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35465) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\iirfilt_rrrf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35478) — Вычислить и вернуть групповую задержку фильтра.
- [`audio\dsp\iirfilt_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35491) — Вывести свойства IIR-фильтра в `stdout`.
- [`audio\dsp\iirfilt_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35503) — Сбросить внутреннее состояние IIR-фильтра.
- [`audio\dsp\iirfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35515) — Задать масштаб выходных данных фильтра.


<a id="family-dsp-iirfiltsos"></a>
### Секции второго порядка

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_b`, `_a` | Три коэффициента числителя и три знаменателя секции второго порядка. |
| `_x`, `_y` | Один входной отсчёт и место для одного выходного. |
| `_fc` | Нормированная частота для вычисления групповой задержки. |

- [`audio\dsp\iirfiltsos_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35528) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\iirfiltsos_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35540) — Создать IIR-фильтр второго порядка.
- [`audio\dsp\iirfiltsos_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35553) — Удалить IIR-секцию второго порядка и освободить всю внутреннюю память.
- [`audio\dsp\iirfiltsos_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35565)
- [`audio\dsp\iirfiltsos_cccf_execute_df1`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35579) — Вычислить выход фильтра прямой формой I.
- [`audio\dsp\iirfiltsos_cccf_execute_df2`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35593) — Вычислить выход фильтра прямой формой II.
- [`audio\dsp\iirfiltsos_cccf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35607) — Вычислить и вернуть групповую задержку фильтра.
- [`audio\dsp\iirfiltsos_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35620) — Вывести свойства IIR-секции второго порядка в `stdout`.
- [`audio\dsp\iirfiltsos_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35632) — Сбросить внутреннее состояние IIR-секции второго порядка.
- [`audio\dsp\iirfiltsos_cccf_set_coefficients`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35644) — Явно задать коэффициенты IIR-фильтра второго порядка.
- [`audio\dsp\iirfiltsos_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35658) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\iirfiltsos_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35670) — Создать IIR-фильтр второго порядка.
- [`audio\dsp\iirfiltsos_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35683) — Удалить IIR-секцию второго порядка и освободить всю внутреннюю память.
- [`audio\dsp\iirfiltsos_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35695)
- [`audio\dsp\iirfiltsos_crcf_execute_df1`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35709) — Вычислить выход фильтра прямой формой I.
- [`audio\dsp\iirfiltsos_crcf_execute_df2`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35723) — Вычислить выход фильтра прямой формой II.
- [`audio\dsp\iirfiltsos_crcf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35737) — Вычислить и вернуть групповую задержку фильтра.
- [`audio\dsp\iirfiltsos_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35750) — Вывести свойства IIR-секции второго порядка в `stdout`.
- [`audio\dsp\iirfiltsos_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35762) — Сбросить внутреннее состояние IIR-секции второго порядка.
- [`audio\dsp\iirfiltsos_crcf_set_coefficients`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35774) — Явно задать коэффициенты IIR-фильтра второго порядка.
- [`audio\dsp\iirfiltsos_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35788) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\iirfiltsos_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35800) — Создать IIR-фильтр второго порядка.
- [`audio\dsp\iirfiltsos_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35813) — Удалить IIR-секцию второго порядка и освободить всю внутреннюю память.
- [`audio\dsp\iirfiltsos_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35825)
- [`audio\dsp\iirfiltsos_rrrf_execute_df1`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35839) — Вычислить выход фильтра прямой формой I.
- [`audio\dsp\iirfiltsos_rrrf_execute_df2`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35853) — Вычислить выход фильтра прямой формой II.
- [`audio\dsp\iirfiltsos_rrrf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35867) — Вычислить и вернуть групповую задержку фильтра.
- [`audio\dsp\iirfiltsos_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35880) — Вывести свойства IIR-секции второго порядка в `stdout`.
- [`audio\dsp\iirfiltsos_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35892) — Сбросить внутреннее состояние IIR-секции второго порядка.
- [`audio\dsp\iirfiltsos_rrrf_set_coefficients`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35904) — Явно задать коэффициенты IIR-фильтра второго порядка.


<a id="family-dsp-hilbert"></a>
### Преобразование Hilbert

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Hilbert-decimator: `2×_n` вещественных входных отсчётов → `_n` комплексных. Interpolator: `_n` комплексных → `2×_n` вещественных. |
| `_ftype`, `_as`, `_ap` | Полудлина FIR либо тип IIR-прототипа; подавление/неравномерность задаются в dB. |

- [`audio\dsp\iirhilbf_c2r_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35918) — Выполнить преобразование Hilbert из комплексного сигнала в вещественный.
- [`audio\dsp\iirhilbf_c2r_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35932) — Преобразовать блок отсчётов Hilbert из комплексных в вещественные.
- [`audio\dsp\iirhilbf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35947) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\iirhilbf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35959) — Создать `iirhilb` с заданными типом, порядком и затуханием в полосах пропускания и задерживания.
- [`audio\dsp\iirhilbf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35974) — Создать `iirhilb` с заданным порядком фильтра и остальными параметрами по умолчанию.
- [`audio\dsp\iirhilbf_decim_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35986) — Выполнить преобразование Hilbert с децимацией из вещественного сигнала в комплексный.
- [`audio\dsp\iirhilbf_decim_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36000) — Выполнить преобразование Hilbert с децимацией блока вещественных отсчётов в комплексные.
- [`audio\dsp\iirhilbf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36015) — Удалить FIR-преобразователь Hilbert и освободить все внутренние объекты и память.
- [`audio\dsp\iirhilbf_interp_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36027) — Выполнить интерполяцию Hilbert: из одного комплексного отсчёта получить два вещественных.
- [`audio\dsp\iirhilbf_interp_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36041) — Выполнить преобразование Hilbert с интерполяцией блока комплексных отсчётов в вещественные.
- [`audio\dsp\iirhilbf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36056) — Вывести внутренние данные IIR-преобразователя Hilbert в `stdout`.
- [`audio\dsp\iirhilbf_r2c_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36068) — Выполнить преобразование Hilbert из вещественного сигнала в комплексный.
- [`audio\dsp\iirhilbf_r2c_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36082) — Преобразовать блок отсчётов Hilbert из вещественных в комплексные.
- [`audio\dsp\iirhilbf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36097) — Сбросить внутреннее состояние IIR-преобразователя Hilbert.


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

- [`audio\dsp\iirinterp_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36109) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\iirinterp_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36121) — Создать IIR-интерполятор с внешними коэффициентами.
- [`audio\dsp\iirinterp_cccf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36137) — Создать интерполятор с прототипом Butterworth по умолчанию.
- [`audio\dsp\iirinterp_cccf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36150) — Создать IIR-интерполятор по прототипу.
- [`audio\dsp\iirinterp_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36170) — Удалить интерполятор и освободить внутреннюю память.
- [`audio\dsp\iirinterp_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36182) — По одному входному отсчёту получить `M` выходных, где `M` — коэффициент интерполяции.
- [`audio\dsp\iirinterp_cccf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36196) — Интерполировать блок входных отсчётов.
- [`audio\dsp\iirinterp_cccf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36211) — Вычислить и вернуть групповую задержку объекта.
- [`audio\dsp\iirinterp_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36224) — Вывести внутренние данные интерполятора в `stdout`.
- [`audio\dsp\iirinterp_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36236)
- [`audio\dsp\iirinterp_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36248) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\iirinterp_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36260) — Создать IIR-интерполятор с внешними коэффициентами.
- [`audio\dsp\iirinterp_crcf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36276) — Создать интерполятор с прототипом Butterworth по умолчанию.
- [`audio\dsp\iirinterp_crcf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36289) — Создать IIR-интерполятор по прототипу.
- [`audio\dsp\iirinterp_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36309) — Удалить интерполятор и освободить внутреннюю память.
- [`audio\dsp\iirinterp_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36321) — По одному входному отсчёту получить `M` выходных, где `M` — коэффициент интерполяции.
- [`audio\dsp\iirinterp_crcf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36335) — Интерполировать блок входных отсчётов.
- [`audio\dsp\iirinterp_crcf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36350) — Вычислить и вернуть групповую задержку объекта.
- [`audio\dsp\iirinterp_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36363) — Вывести внутренние данные интерполятора в `stdout`.
- [`audio\dsp\iirinterp_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36375)
- [`audio\dsp\iirinterp_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36387) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\iirinterp_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36399) — Создать IIR-интерполятор с внешними коэффициентами.
- [`audio\dsp\iirinterp_rrrf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36415) — Создать интерполятор с прототипом Butterworth по умолчанию.
- [`audio\dsp\iirinterp_rrrf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36428) — Создать IIR-интерполятор по прототипу.
- [`audio\dsp\iirinterp_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36448) — Удалить интерполятор и освободить внутреннюю память.
- [`audio\dsp\iirinterp_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36460) — По одному входному отсчёту получить `M` выходных, где `M` — коэффициент интерполяции.
- [`audio\dsp\iirinterp_rrrf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36474) — Интерполировать блок входных отсчётов.
- [`audio\dsp\iirinterp_rrrf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36489) — Вычислить и вернуть групповую задержку объекта.
- [`audio\dsp\iirinterp_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36502) — Вывести внутренние данные интерполятора в `stdout`.
- [`audio\dsp\iirinterp_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36514)


<a id="family-dsp-filter-analysis"></a>
### Характеристики фильтра

| Аргументы | Назначение и использование |
| --- | --- |
| `_h`, `_h_len` | Коэффициенты фильтра и число коэффициентов. |
| `_g`, `_g_len`, `_lag` | Второй фильтр и его длина для корреляции; `_lag` — сдвиг в отсчётах. |
| `_fc`, `_H`, `_nfft` | Нормированная частота, место для комплексного отклика и размер FFT при оценке характеристик. |
| `_rms`, `_max` | Выходные RMS и максимальное значение характеристики, вычисляемой выбранной функцией. |

- [`audio\dsp\liquid_filter_autocorr`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37090)
- [`audio\dsp\liquid_filter_crosscorr`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37104)
- [`audio\dsp\liquid_filter_energy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37120) — Вычислить относительную энергию вне полосы.
- [`audio\dsp\liquid_filter_isi`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37135)
- [`audio\dsp\liquid_freqrespcf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37480) — Получить частотную характеристику на заданной частоте по комплексным коэффициентам фильтра.
- [`audio\dsp\liquid_freqrespf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37495) — Получить частотную характеристику на заданной частоте по вещественным коэффициентам фильтра.
- [`audio\dsp\liquid_levinson`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37791) — Решить уравнения Yule–Walker рекурсией Levinson–Durbin для симметричной автокорреляции.
- [`audio\dsp\liquid_lpc`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38185) — Вычислить коэффициенты линейного предсказания для входного сигнала `_x`.


<a id="family-dsp-ordfilt"></a>
### Порядковые статистики

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_n`, `_k`, `_m` | Длина окна и ранг выбираемого элемента; конкретный конструктор задаёт окно `_n` или `2×_m+1`. |
| `_x`, `_y`, `_n` | Входные `_x` и выходные `_y` отсчёты; блочные формы обрабатывают `_n` элементов. |

- [`audio\dsp\ordfilt_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43815) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\ordfilt_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43827) — Создать фильтр порядковой статистики с заданными размером буфера и индексом выбираемого отсчёта.
- [`audio\dsp\ordfilt_rrrf_create_medfilt`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43840) — Создать медианный фильтр с заданной полудлиной буфера.
- [`audio\dsp\ordfilt_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43852) — Удалить фильтр и освободить всю внутреннюю память.
- [`audio\dsp\ordfilt_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43864) — Выполнить фильтрацию внутреннего буфера.
- [`audio\dsp\ordfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43877) — Обработать блок отсчётов; допускается совпадение входного и выходного массивов `_x` и `_y`.
- [`audio\dsp\ordfilt_rrrf_execute_one`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43892) — Обработать один отсчёт фильтром; эквивалентно `push()` и `execute()`.
- [`audio\dsp\ordfilt_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43906) — Вывести сведения о фильтре в `stdout`.
- [`audio\dsp\ordfilt_rrrf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43918) — Добавить отсчёт во внутренний буфер фильтра.
- [`audio\dsp\ordfilt_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43931) — Сбросить внутренний буфер фильтра.
- [`audio\dsp\ordfilt_rrrf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43943) — Записать блок отсчётов во внутренний буфер объекта.


<a id="family-dsp-resamp2"></a>
### Изменение частоты в два раза

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y0`, `_y1` | Два входных отсчёта `_x` и два выхода банка: низкочастотный `_y0` и высокочастотный `_y1`. |

- [`audio\dsp\resamp2_cccf_filter_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46978) — Обработать один отсчёт `x` полуполосным фильтром: `y₀` — выход нижних частот, `y₁` — верхних.
- [`audio\dsp\resamp2_crcf_filter_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47164) — Обработать один отсчёт `x` полуполосным фильтром: `y₀` — выход нижних частот, `y₁` — верхних.
- [`audio\dsp\resamp2_rrrf_filter_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47350) — Обработать один отсчёт `x` полуполосным фильтром: `y₀` — выход нижних частот, `y₁` — верхних.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
