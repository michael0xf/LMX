# Фильтры — 2

Фильтры — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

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

- `audio\dsp\iirdecim_cccf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\iirdecim_cccf_create` — Создать IIR-дециматор с внешними коэффициентами.
- `audio\dsp\iirdecim_cccf_create_default` — Создать дециматор с прототипом Butterworth по умолчанию.
- `audio\dsp\iirdecim_cccf_create_prototype` — Создать IIR-дециматор по прототипу.
- `audio\dsp\iirdecim_cccf_destroy` — Удалить дециматор и освободить внутреннюю память.
- `audio\dsp\iirdecim_cccf_execute` — Выполнить децимацию `_M` входных отсчётов.
- `audio\dsp\iirdecim_cccf_execute_block` — Выполнить децимацию блока из `_n*_M` входных отсчётов.
- `audio\dsp\iirdecim_cccf_groupdelay` — Вычислить и вернуть групповую задержку объекта.
- `audio\dsp\iirdecim_cccf_print` — Вывести внутренние данные дециматора.
- `audio\dsp\iirdecim_cccf_reset`
- `audio\dsp\iirdecim_crcf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\iirdecim_crcf_create` — Создать IIR-дециматор с внешними коэффициентами.
- `audio\dsp\iirdecim_crcf_create_default` — Создать дециматор с прототипом Butterworth по умолчанию.
- `audio\dsp\iirdecim_crcf_create_prototype` — Создать IIR-дециматор по прототипу.
- `audio\dsp\iirdecim_crcf_destroy` — Удалить дециматор и освободить внутреннюю память.
- `audio\dsp\iirdecim_crcf_execute` — Выполнить децимацию `_M` входных отсчётов.
- `audio\dsp\iirdecim_crcf_execute_block` — Выполнить децимацию блока из `_n*_M` входных отсчётов.
- `audio\dsp\iirdecim_crcf_groupdelay` — Вычислить и вернуть групповую задержку объекта.
- `audio\dsp\iirdecim_crcf_print` — Вывести внутренние данные дециматора.
- `audio\dsp\iirdecim_crcf_reset`
- `audio\dsp\iirdecim_rrrf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\iirdecim_rrrf_create` — Создать IIR-дециматор с внешними коэффициентами.
- `audio\dsp\iirdecim_rrrf_create_default` — Создать дециматор с прототипом Butterworth по умолчанию.
- `audio\dsp\iirdecim_rrrf_create_prototype` — Создать IIR-дециматор по прототипу.
- `audio\dsp\iirdecim_rrrf_destroy` — Удалить дециматор и освободить внутреннюю память.
- `audio\dsp\iirdecim_rrrf_execute` — Выполнить децимацию `_M` входных отсчётов.
- `audio\dsp\iirdecim_rrrf_execute_block` — Выполнить децимацию блока из `_n*_M` входных отсчётов.
- `audio\dsp\iirdecim_rrrf_groupdelay` — Вычислить и вернуть групповую задержку объекта.
- `audio\dsp\iirdecim_rrrf_print` — Вывести внутренние данные дециматора.
- `audio\dsp\iirdecim_rrrf_reset`


<a id="family-dsp-design"></a>
### Коэффициенты и прототипы фильтров

- `audio\dsp\iirdes_dzpk2sosf` — Преобразовать дискретные нули, полюса и усиление в секции второго порядка.
- `audio\dsp\iirdes_dzpk2tff` — Преобразовать дискретные нули, полюса и усиление в передаточную функцию.
- `audio\dsp\iirdes_dzpk_lp2bp` — Преобразовать цифровой фильтр нижних частот в полосовой в представлении нулей, полюсов и усиления.
- `audio\dsp\iirdes_dzpk_lp2hp` — Преобразовать цифровой фильтр нижних частот в фильтр верхних частот в представлении нулей, полюсов и усиления.
- `audio\dsp\iirdes_freqprewarp` — Вычислить коэффициент предварительной коррекции частоты.
- `audio\dsp\iirdes_isstable` — Проверить устойчивость IIR-фильтра.
- `audio\dsp\iirdes_pll_active_PI`
- `audio\dsp\iirdes_pll_active_lag`
- `audio\dsp\liquid_firdes_arkaiser` — Рассчитать приближённый корневой фильтр Nyquist–Kaiser.
- `audio\dsp\liquid_firdes_doppler` — Рассчитать FIR-фильтр Doppler.
- `audio\dsp\liquid_firdes_farcsech` — Рассчитать фильтры Nyquist и root-Nyquist с обращённым ареасекансным профилем.
- `audio\dsp\liquid_firdes_fexp` — Рассчитать фильтры Nyquist и root-Nyquist с обращённым экспоненциальным профилем.
- `audio\dsp\liquid_firdes_fsech` — Рассчитать фильтры Nyquist и root-Nyquist с обращённым гиперболическим секансом.
- `audio\dsp\liquid_firdes_gmskrx`
- `audio\dsp\liquid_firdes_gmsktx` — Рассчитать передающий и приёмный фильтры GMSK.
- `audio\dsp\liquid_firdes_hM3` — Рассчитать корневой фильтр Nyquist harris–Moerder.
- `audio\dsp\liquid_firdes_kaiser` — Рассчитать FIR-фильтр с окном Kaiser.
- `audio\dsp\liquid_firdes_notch` — Рассчитать режекторный FIR-фильтр.
- `audio\dsp\liquid_firdes_prototype` — Рассчитать фильтр Nyquist или корневой фильтр Nyquist по прототипу.
- `audio\dsp\liquid_firdes_rcos` — Рассчитать фильтр Nyquist с приподнятым косинусом.
- `audio\dsp\liquid_firdes_rfarcsech`
- `audio\dsp\liquid_firdes_rfexp`
- `audio\dsp\liquid_firdes_rfsech`
- `audio\dsp\liquid_firdes_rkaiser` — Рассчитать корневой фильтр Nyquist–Kaiser.
- `audio\dsp\liquid_firdes_rrcos` — Рассчитать корневой фильтр Nyquist с приподнятым косинусом.
- `audio\dsp\liquid_firdes_windowf` — Рассчитать FIR-фильтр общим оконным методом.
- `audio\dsp\liquid_firdespm_halfband_as` — Рассчитать полуполосный фильтр Parks–McClellan по длине и подавлению в полосе задерживания.
- `audio\dsp\liquid_firdespm_halfband_ft` — Рассчитать полуполосный фильтр Parks–McClellan по длине и ширине переходной полосы.
- `audio\dsp\liquid_iirdes` — Рассчитать IIR-фильтр по шаблону.


<a id="family-dsp-iirfilt"></a>
### IIR-фильтры

- `audio\dsp\iirfilt_cccf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\iirfilt_cccf_create` — Создать IIR-фильтр с внешними коэффициентами.
- `audio\dsp\iirfilt_cccf_create_dc_blocker` — Создать фильтр подавления постоянной составляющей первого порядка: `H(z) = (1 - z⁻¹)/(1 - (1-α)z⁻¹)`.
- `audio\dsp\iirfilt_cccf_create_differentiator` — Создать дифференцирующий фильтр восьмого порядка.
- `audio\dsp\iirfilt_cccf_create_integrator` — Создать интегрирующий фильтр восьмого порядка.
- `audio\dsp\iirfilt_cccf_create_lowpass` — Создать простой IIR-фильтр нижних частот Butterworth.
- `audio\dsp\iirfilt_cccf_create_pll` — Создать фильтр интегрирующей петли фазовой синхронизации второго порядка с активным запаздыванием.
- `audio\dsp\iirfilt_cccf_create_prototype` — Создать IIR-фильтр по шаблону проектирования.
- `audio\dsp\iirfilt_cccf_create_sos` — Создать IIR-фильтр из секций второго порядка с внешними коэффициентами.
- `audio\dsp\iirfilt_cccf_destroy` — Удалить IIR-фильтр и освободить всю внутреннюю память.
- `audio\dsp\iirfilt_cccf_execute` — Вычислить выход фильтра по одному входному отсчёту.
- `audio\dsp\iirfilt_cccf_execute_block` — Обработать блок отсчётов; входной и выходной буферы могут совпадать.
- `audio\dsp\iirfilt_cccf_freqresponse` — Вычислить комплексную частотную характеристику фильтра.
- `audio\dsp\iirfilt_cccf_get_length`
- `audio\dsp\iirfilt_cccf_get_psd` — Вычислить спектральную плотность мощности фильтра в децибелах.
- `audio\dsp\iirfilt_cccf_get_scale` — Получить масштаб выходных данных фильтра.
- `audio\dsp\iirfilt_cccf_groupdelay` — Вычислить и вернуть групповую задержку фильтра.
- `audio\dsp\iirfilt_cccf_print` — Вывести свойства IIR-фильтра в `stdout`.
- `audio\dsp\iirfilt_cccf_reset` — Сбросить внутреннее состояние IIR-фильтра.
- `audio\dsp\iirfilt_cccf_set_scale` — Задать масштаб выходных данных фильтра.
- `audio\dsp\iirfilt_crcf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\iirfilt_crcf_create` — Создать IIR-фильтр с внешними коэффициентами.
- `audio\dsp\iirfilt_crcf_create_dc_blocker` — Создать фильтр подавления постоянной составляющей первого порядка: `H(z) = (1 - z⁻¹)/(1 - (1-α)z⁻¹)`.
- `audio\dsp\iirfilt_crcf_create_differentiator` — Создать дифференцирующий фильтр восьмого порядка.
- `audio\dsp\iirfilt_crcf_create_integrator` — Создать интегрирующий фильтр восьмого порядка.
- `audio\dsp\iirfilt_crcf_create_lowpass` — Создать простой IIR-фильтр нижних частот Butterworth.
- `audio\dsp\iirfilt_crcf_create_pll` — Создать фильтр интегрирующей петли фазовой синхронизации второго порядка с активным запаздыванием.
- `audio\dsp\iirfilt_crcf_create_prototype` — Создать IIR-фильтр по шаблону проектирования.
- `audio\dsp\iirfilt_crcf_create_sos` — Создать IIR-фильтр из секций второго порядка с внешними коэффициентами.
- `audio\dsp\iirfilt_crcf_destroy` — Удалить IIR-фильтр и освободить всю внутреннюю память.
- `audio\dsp\iirfilt_crcf_execute` — Вычислить выход фильтра по одному входному отсчёту.
- `audio\dsp\iirfilt_crcf_execute_block` — Обработать блок отсчётов; входной и выходной буферы могут совпадать.
- `audio\dsp\iirfilt_crcf_freqresponse` — Вычислить комплексную частотную характеристику фильтра.
- `audio\dsp\iirfilt_crcf_get_length`
- `audio\dsp\iirfilt_crcf_get_psd` — Вычислить спектральную плотность мощности фильтра в децибелах.
- `audio\dsp\iirfilt_crcf_get_scale` — Получить масштаб выходных данных фильтра.
- `audio\dsp\iirfilt_crcf_groupdelay` — Вычислить и вернуть групповую задержку фильтра.
- `audio\dsp\iirfilt_crcf_print` — Вывести свойства IIR-фильтра в `stdout`.
- `audio\dsp\iirfilt_crcf_reset` — Сбросить внутреннее состояние IIR-фильтра.
- `audio\dsp\iirfilt_crcf_set_scale` — Задать масштаб выходных данных фильтра.
- `audio\dsp\iirfilt_rrrf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\iirfilt_rrrf_create` — Создать IIR-фильтр с внешними коэффициентами.
- `audio\dsp\iirfilt_rrrf_create_dc_blocker` — Создать фильтр подавления постоянной составляющей первого порядка: `H(z) = (1 - z⁻¹)/(1 - (1-α)z⁻¹)`.
- `audio\dsp\iirfilt_rrrf_create_differentiator` — Создать дифференцирующий фильтр восьмого порядка.
- `audio\dsp\iirfilt_rrrf_create_integrator` — Создать интегрирующий фильтр восьмого порядка.
- `audio\dsp\iirfilt_rrrf_create_lowpass` — Создать простой IIR-фильтр нижних частот Butterworth.
- `audio\dsp\iirfilt_rrrf_create_pll` — Создать фильтр интегрирующей петли фазовой синхронизации второго порядка с активным запаздыванием.
- `audio\dsp\iirfilt_rrrf_create_prototype` — Создать IIR-фильтр по шаблону проектирования.
- `audio\dsp\iirfilt_rrrf_create_sos` — Создать IIR-фильтр из секций второго порядка с внешними коэффициентами.
- `audio\dsp\iirfilt_rrrf_destroy` — Удалить IIR-фильтр и освободить всю внутреннюю память.
- `audio\dsp\iirfilt_rrrf_execute` — Вычислить выход фильтра по одному входному отсчёту.
- `audio\dsp\iirfilt_rrrf_execute_block` — Обработать блок отсчётов; входной и выходной буферы могут совпадать.
- `audio\dsp\iirfilt_rrrf_freqresponse` — Вычислить комплексную частотную характеристику фильтра.
- `audio\dsp\iirfilt_rrrf_get_length`
- `audio\dsp\iirfilt_rrrf_get_psd` — Вычислить спектральную плотность мощности фильтра в децибелах.
- `audio\dsp\iirfilt_rrrf_get_scale` — Получить масштаб выходных данных фильтра.
- `audio\dsp\iirfilt_rrrf_groupdelay` — Вычислить и вернуть групповую задержку фильтра.
- `audio\dsp\iirfilt_rrrf_print` — Вывести свойства IIR-фильтра в `stdout`.
- `audio\dsp\iirfilt_rrrf_reset` — Сбросить внутреннее состояние IIR-фильтра.
- `audio\dsp\iirfilt_rrrf_set_scale` — Задать масштаб выходных данных фильтра.


<a id="family-dsp-iirfiltsos"></a>
### Секции второго порядка

- `audio\dsp\iirfiltsos_cccf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\iirfiltsos_cccf_create` — Создать IIR-фильтр второго порядка.
- `audio\dsp\iirfiltsos_cccf_destroy` — Удалить IIR-секцию второго порядка и освободить всю внутреннюю память.
- `audio\dsp\iirfiltsos_cccf_execute`
- `audio\dsp\iirfiltsos_cccf_execute_df1` — Вычислить выход фильтра прямой формой I.
- `audio\dsp\iirfiltsos_cccf_execute_df2` — Вычислить выход фильтра прямой формой II.
- `audio\dsp\iirfiltsos_cccf_groupdelay` — Вычислить и вернуть групповую задержку фильтра.
- `audio\dsp\iirfiltsos_cccf_print` — Вывести свойства IIR-секции второго порядка в `stdout`.
- `audio\dsp\iirfiltsos_cccf_reset` — Сбросить внутреннее состояние IIR-секции второго порядка.
- `audio\dsp\iirfiltsos_cccf_set_coefficients` — Явно задать коэффициенты IIR-фильтра второго порядка.
- `audio\dsp\iirfiltsos_crcf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\iirfiltsos_crcf_create` — Создать IIR-фильтр второго порядка.
- `audio\dsp\iirfiltsos_crcf_destroy` — Удалить IIR-секцию второго порядка и освободить всю внутреннюю память.
- `audio\dsp\iirfiltsos_crcf_execute`
- `audio\dsp\iirfiltsos_crcf_execute_df1` — Вычислить выход фильтра прямой формой I.
- `audio\dsp\iirfiltsos_crcf_execute_df2` — Вычислить выход фильтра прямой формой II.
- `audio\dsp\iirfiltsos_crcf_groupdelay` — Вычислить и вернуть групповую задержку фильтра.
- `audio\dsp\iirfiltsos_crcf_print` — Вывести свойства IIR-секции второго порядка в `stdout`.
- `audio\dsp\iirfiltsos_crcf_reset` — Сбросить внутреннее состояние IIR-секции второго порядка.
- `audio\dsp\iirfiltsos_crcf_set_coefficients` — Явно задать коэффициенты IIR-фильтра второго порядка.
- `audio\dsp\iirfiltsos_rrrf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\iirfiltsos_rrrf_create` — Создать IIR-фильтр второго порядка.
- `audio\dsp\iirfiltsos_rrrf_destroy` — Удалить IIR-секцию второго порядка и освободить всю внутреннюю память.
- `audio\dsp\iirfiltsos_rrrf_execute`
- `audio\dsp\iirfiltsos_rrrf_execute_df1` — Вычислить выход фильтра прямой формой I.
- `audio\dsp\iirfiltsos_rrrf_execute_df2` — Вычислить выход фильтра прямой формой II.
- `audio\dsp\iirfiltsos_rrrf_groupdelay` — Вычислить и вернуть групповую задержку фильтра.
- `audio\dsp\iirfiltsos_rrrf_print` — Вывести свойства IIR-секции второго порядка в `stdout`.
- `audio\dsp\iirfiltsos_rrrf_reset` — Сбросить внутреннее состояние IIR-секции второго порядка.
- `audio\dsp\iirfiltsos_rrrf_set_coefficients` — Явно задать коэффициенты IIR-фильтра второго порядка.


<a id="family-dsp-hilbert"></a>
### Преобразование Hilbert

- `audio\dsp\iirhilbf_c2r_execute` — Выполнить преобразование Hilbert из комплексного сигнала в вещественный.
- `audio\dsp\iirhilbf_c2r_execute_block` — Преобразовать блок отсчётов Hilbert из комплексных в вещественные.
- `audio\dsp\iirhilbf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\iirhilbf_create` — Создать `iirhilb` с заданными типом, порядком и затуханием в полосах пропускания и задерживания.
- `audio\dsp\iirhilbf_create_default` — Создать `iirhilb` с заданным порядком фильтра и остальными параметрами по умолчанию.
- `audio\dsp\iirhilbf_decim_execute` — Выполнить преобразование Hilbert с децимацией из вещественного сигнала в комплексный.
- `audio\dsp\iirhilbf_decim_execute_block` — Выполнить преобразование Hilbert с децимацией блока вещественных отсчётов в комплексные.
- `audio\dsp\iirhilbf_destroy` — Удалить FIR-преобразователь Hilbert и освободить все внутренние объекты и память.
- `audio\dsp\iirhilbf_interp_execute` — Выполнить интерполяцию Hilbert: из одного комплексного отсчёта получить два вещественных.
- `audio\dsp\iirhilbf_interp_execute_block` — Выполнить преобразование Hilbert с интерполяцией блока комплексных отсчётов в вещественные.
- `audio\dsp\iirhilbf_print` — Вывести внутренние данные IIR-преобразователя Hilbert в `stdout`.
- `audio\dsp\iirhilbf_r2c_execute` — Выполнить преобразование Hilbert из вещественного сигнала в комплексный.
- `audio\dsp\iirhilbf_r2c_execute_block` — Преобразовать блок отсчётов Hilbert из вещественных в комплексные.
- `audio\dsp\iirhilbf_reset` — Сбросить внутреннее состояние IIR-преобразователя Hilbert.


<a id="family-dsp-iirinterp"></a>
### Интерполяция с IIR-фильтром

- `audio\dsp\iirinterp_cccf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\iirinterp_cccf_create` — Создать IIR-интерполятор с внешними коэффициентами.
- `audio\dsp\iirinterp_cccf_create_default` — Создать интерполятор с прототипом Butterworth по умолчанию.
- `audio\dsp\iirinterp_cccf_create_prototype` — Создать IIR-интерполятор по прототипу.
- `audio\dsp\iirinterp_cccf_destroy` — Удалить интерполятор и освободить внутреннюю память.
- `audio\dsp\iirinterp_cccf_execute` — По одному входному отсчёту получить `M` выходных, где `M` — коэффициент интерполяции.
- `audio\dsp\iirinterp_cccf_execute_block` — Интерполировать блок входных отсчётов.
- `audio\dsp\iirinterp_cccf_groupdelay` — Вычислить и вернуть групповую задержку объекта.
- `audio\dsp\iirinterp_cccf_print` — Вывести внутренние данные интерполятора в `stdout`.
- `audio\dsp\iirinterp_cccf_reset`
- `audio\dsp\iirinterp_crcf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\iirinterp_crcf_create` — Создать IIR-интерполятор с внешними коэффициентами.
- `audio\dsp\iirinterp_crcf_create_default` — Создать интерполятор с прототипом Butterworth по умолчанию.
- `audio\dsp\iirinterp_crcf_create_prototype` — Создать IIR-интерполятор по прототипу.
- `audio\dsp\iirinterp_crcf_destroy` — Удалить интерполятор и освободить внутреннюю память.
- `audio\dsp\iirinterp_crcf_execute` — По одному входному отсчёту получить `M` выходных, где `M` — коэффициент интерполяции.
- `audio\dsp\iirinterp_crcf_execute_block` — Интерполировать блок входных отсчётов.
- `audio\dsp\iirinterp_crcf_groupdelay` — Вычислить и вернуть групповую задержку объекта.
- `audio\dsp\iirinterp_crcf_print` — Вывести внутренние данные интерполятора в `stdout`.
- `audio\dsp\iirinterp_crcf_reset`
- `audio\dsp\iirinterp_rrrf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\iirinterp_rrrf_create` — Создать IIR-интерполятор с внешними коэффициентами.
- `audio\dsp\iirinterp_rrrf_create_default` — Создать интерполятор с прототипом Butterworth по умолчанию.
- `audio\dsp\iirinterp_rrrf_create_prototype` — Создать IIR-интерполятор по прототипу.
- `audio\dsp\iirinterp_rrrf_destroy` — Удалить интерполятор и освободить внутреннюю память.
- `audio\dsp\iirinterp_rrrf_execute` — По одному входному отсчёту получить `M` выходных, где `M` — коэффициент интерполяции.
- `audio\dsp\iirinterp_rrrf_execute_block` — Интерполировать блок входных отсчётов.
- `audio\dsp\iirinterp_rrrf_groupdelay` — Вычислить и вернуть групповую задержку объекта.
- `audio\dsp\iirinterp_rrrf_print` — Вывести внутренние данные интерполятора в `stdout`.
- `audio\dsp\iirinterp_rrrf_reset`


<a id="family-dsp-filter-analysis"></a>
### Характеристики фильтра

- `audio\dsp\liquid_filter_autocorr`
- `audio\dsp\liquid_filter_crosscorr`
- `audio\dsp\liquid_filter_energy` — Вычислить относительную энергию вне полосы.
- `audio\dsp\liquid_filter_isi`
- `audio\dsp\liquid_freqrespcf` — Получить частотную характеристику на заданной частоте по комплексным коэффициентам фильтра.
- `audio\dsp\liquid_freqrespf` — Получить частотную характеристику на заданной частоте по вещественным коэффициентам фильтра.
- `audio\dsp\liquid_levinson` — Решить уравнения Yule–Walker рекурсией Levinson–Durbin для симметричной автокорреляции.
- `audio\dsp\liquid_lpc` — Вычислить коэффициенты линейного предсказания для входного сигнала `_x`.


<a id="family-dsp-ordfilt"></a>
### Порядковые статистики

- `audio\dsp\ordfilt_rrrf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\ordfilt_rrrf_create` — Создать фильтр порядковой статистики с заданными размером буфера и индексом выбираемого отсчёта.
- `audio\dsp\ordfilt_rrrf_create_medfilt` — Создать медианный фильтр с заданной полудлиной буфера.
- `audio\dsp\ordfilt_rrrf_destroy` — Удалить фильтр и освободить всю внутреннюю память.
- `audio\dsp\ordfilt_rrrf_execute` — Выполнить фильтрацию внутреннего буфера.
- `audio\dsp\ordfilt_rrrf_execute_block` — Обработать блок отсчётов; допускается совпадение входного и выходного массивов `_x` и `_y`.
- `audio\dsp\ordfilt_rrrf_execute_one` — Обработать один отсчёт фильтром; эквивалентно `push()` и `execute()`.
- `audio\dsp\ordfilt_rrrf_print` — Вывести сведения о фильтре в `stdout`.
- `audio\dsp\ordfilt_rrrf_push` — Добавить отсчёт во внутренний буфер фильтра.
- `audio\dsp\ordfilt_rrrf_reset` — Сбросить внутренний буфер фильтра.
- `audio\dsp\ordfilt_rrrf_write` — Записать блок отсчётов во внутренний буфер объекта.


<a id="family-dsp-resamp2"></a>
### Изменение частоты в два раза

- `audio\dsp\resamp2_cccf_filter_execute` — Обработать один отсчёт `x` полуполосным фильтром: `y₀` — выход нижних частот, `y₁` — верхних.
- `audio\dsp\resamp2_crcf_filter_execute` — Обработать один отсчёт `x` полуполосным фильтром: `y₀` — выход нижних частот, `y₁` — верхних.
- `audio\dsp\resamp2_rrrf_filter_execute` — Обработать один отсчёт `x` полуполосным фильтром: `y₀` — выход нижних частот, `y₁` — верхних.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
