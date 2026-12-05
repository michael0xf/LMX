# Фильтры — 1

Фильтры — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Группа: `audio\dsp`.

FIR-фильтр хранит коэффициенты и историю входных отсчётов. Расчёт прототипа подготавливает коэффициенты; обработка применяет их к потоку. Банк фильтров содержит несколько фаз или каналов, между которыми выбирает соответствующая операция.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-filters"></a>
## Фильтры

Проектирование фильтров и обработка последовательностей отсчётов.


<a id="family-dsp-design"></a>
### Коэффициенты и прототипы фильтров

- `audio\dsp\bessel_azpkf`
- `audio\dsp\bilinear_nd` — Вычислить билинейное z-преобразование через полиномиальные разложения числителя и знаменателя.
- `audio\dsp\bilinear_zpkf` — Преобразовать аналоговое представление нулей, полюсов и усиления в дискретное билинейным z-преобразованием.
- `audio\dsp\butter_azpkf` — Вычислить аналоговые нули, полюса и усиление выбранного типа фильтра.
- `audio\dsp\cheby1_azpkf`
- `audio\dsp\cheby2_azpkf`
- `audio\dsp\ellip_azpkf`
- `audio\dsp\estimate_req_filter_As` — Оценить подавление фильтра в полосе задерживания.
- `audio\dsp\estimate_req_filter_df` — Оценить ширину переходной полосы фильтра.
- `audio\dsp\estimate_req_filter_len` — Оценить требуемую длину фильтра.
- `audio\dsp\fir_group_delay` — Вычислить групповую задержку FIR-фильтра.
- `audio\dsp\firdespm_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\firdespm_create`
- `audio\dsp\firdespm_create_callback` — Создать объект проектирования FIR-фильтра с пользовательским callback.
- `audio\dsp\firdespm_destroy`
- `audio\dsp\firdespm_execute` — Рассчитать фильтр и сохранить коэффициенты в `_h`.
- `audio\dsp\firdespm_lowpass` — Рассчитать простой фильтр нижних частот.
- `audio\dsp\firdespm_print` — Вывести внутренние данные проектировщика FIR-фильтра.
- `audio\dsp\firdespm_run` — Рассчитать фильтр, выполнив полный цикл создания и удаления рабочего объекта.
- `audio\dsp\iir_group_delay` — Вычислить групповую задержку IIR-фильтра.


<a id="family-dsp-firdecim"></a>
### Децимация с FIR-фильтром

- `audio\dsp\firdecim_cccf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\firdecim_cccf_create` — Создать дециматор с внешними коэффициентами.
- `audio\dsp\firdecim_cccf_create_kaiser` — Создать дециматор по прототипу оконной sinc-функции Kaiser–Bessel.
- `audio\dsp\firdecim_cccf_create_prototype` — Создать дециматор по прототипу фильтра.
- `audio\dsp\firdecim_cccf_destroy` — Удалить дециматор и освободить всю внутреннюю память.
- `audio\dsp\firdecim_cccf_execute` — Выполнить децимацию `_M` входных отсчётов.
- `audio\dsp\firdecim_cccf_execute_block` — Выполнить децимацию блока из `_n*_M` входных отсчётов.
- `audio\dsp\firdecim_cccf_freqresp` — Вычислить комплексную частотную характеристику дециматора `H` на частоте `f_c` по коэффициентам фильтра-прототипа.
- `audio\dsp\firdecim_cccf_get_decim_rate` — Получить целочисленный коэффициент децимации.
- `audio\dsp\firdecim_cccf_get_scale` — Получить масштаб выходных данных дециматора.
- `audio\dsp\firdecim_cccf_print` — Вывести свойства дециматора в `stdout`.
- `audio\dsp\firdecim_cccf_reset` — Сбросить внутреннее состояние дециматора.
- `audio\dsp\firdecim_cccf_set_scale` — Задать масштаб выходных данных дециматора.
- `audio\dsp\firdecim_crcf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\firdecim_crcf_create` — Создать дециматор с внешними коэффициентами.
- `audio\dsp\firdecim_crcf_create_kaiser` — Создать дециматор по прототипу оконной sinc-функции Kaiser–Bessel.
- `audio\dsp\firdecim_crcf_create_prototype` — Создать дециматор по прототипу фильтра.
- `audio\dsp\firdecim_crcf_destroy` — Удалить дециматор и освободить всю внутреннюю память.
- `audio\dsp\firdecim_crcf_execute` — Выполнить децимацию `_M` входных отсчётов.
- `audio\dsp\firdecim_crcf_execute_block` — Выполнить децимацию блока из `_n*_M` входных отсчётов.
- `audio\dsp\firdecim_crcf_freqresp` — Вычислить комплексную частотную характеристику дециматора `H` на частоте `f_c` по коэффициентам фильтра-прототипа.
- `audio\dsp\firdecim_crcf_get_decim_rate` — Получить целочисленный коэффициент децимации.
- `audio\dsp\firdecim_crcf_get_scale` — Получить масштаб выходных данных дециматора.
- `audio\dsp\firdecim_crcf_print` — Вывести свойства дециматора в `stdout`.
- `audio\dsp\firdecim_crcf_reset` — Сбросить внутреннее состояние дециматора.
- `audio\dsp\firdecim_crcf_set_scale` — Задать масштаб выходных данных дециматора.
- `audio\dsp\firdecim_rrrf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\firdecim_rrrf_create` — Создать дециматор с внешними коэффициентами.
- `audio\dsp\firdecim_rrrf_create_kaiser` — Создать дециматор по прототипу оконной sinc-функции Kaiser–Bessel.
- `audio\dsp\firdecim_rrrf_create_prototype` — Создать дециматор по прототипу фильтра.
- `audio\dsp\firdecim_rrrf_destroy` — Удалить дециматор и освободить всю внутреннюю память.
- `audio\dsp\firdecim_rrrf_execute` — Выполнить децимацию `_M` входных отсчётов.
- `audio\dsp\firdecim_rrrf_execute_block` — Выполнить децимацию блока из `_n*_M` входных отсчётов.
- `audio\dsp\firdecim_rrrf_freqresp` — Вычислить комплексную частотную характеристику дециматора `H` на частоте `f_c` по коэффициентам фильтра-прототипа.
- `audio\dsp\firdecim_rrrf_get_decim_rate` — Получить целочисленный коэффициент децимации.
- `audio\dsp\firdecim_rrrf_get_scale` — Получить масштаб выходных данных дециматора.
- `audio\dsp\firdecim_rrrf_print` — Вывести свойства дециматора в `stdout`.
- `audio\dsp\firdecim_rrrf_reset` — Сбросить внутреннее состояние дециматора.
- `audio\dsp\firdecim_rrrf_set_scale` — Задать масштаб выходных данных дециматора.


<a id="family-dsp-firfarrow"></a>
### Фильтры Farrow

- `audio\dsp\firfarrow_crcf_create`
- `audio\dsp\firfarrow_crcf_destroy` — Удалить фильтр Farrow и освободить всю внутреннюю память.
- `audio\dsp\firfarrow_crcf_execute` — Вычислить внутреннее скалярное произведение фильтра Farrow.
- `audio\dsp\firfarrow_crcf_execute_block` — Обработать блок отсчётов фильтром Farrow.
- `audio\dsp\firfarrow_crcf_freqresponse` — Вычислить комплексную частотную характеристику.
- `audio\dsp\firfarrow_crcf_get_coefficients` — Получить коэффициенты фильтра Farrow.
- `audio\dsp\firfarrow_crcf_get_length` — Получить число коэффициентов фильтра Farrow.
- `audio\dsp\firfarrow_crcf_groupdelay` — Вычислить групповую задержку в отсчётах.
- `audio\dsp\firfarrow_crcf_print` — Вывести внутренние свойства фильтра Farrow.
- `audio\dsp\firfarrow_crcf_push` — Добавить отсчёт в фильтр Farrow.
- `audio\dsp\firfarrow_crcf_reset` — Сбросить внутреннее состояние фильтра Farrow.
- `audio\dsp\firfarrow_crcf_set_delay` — Задать дробную задержку фильтра Farrow.
- `audio\dsp\firfarrow_rrrf_create`
- `audio\dsp\firfarrow_rrrf_destroy` — Удалить фильтр Farrow и освободить всю внутреннюю память.
- `audio\dsp\firfarrow_rrrf_execute` — Вычислить внутреннее скалярное произведение фильтра Farrow.
- `audio\dsp\firfarrow_rrrf_execute_block` — Обработать блок отсчётов фильтром Farrow.
- `audio\dsp\firfarrow_rrrf_freqresponse` — Вычислить комплексную частотную характеристику.
- `audio\dsp\firfarrow_rrrf_get_coefficients` — Получить коэффициенты фильтра Farrow.
- `audio\dsp\firfarrow_rrrf_get_length` — Получить число коэффициентов фильтра Farrow.
- `audio\dsp\firfarrow_rrrf_groupdelay` — Вычислить групповую задержку в отсчётах.
- `audio\dsp\firfarrow_rrrf_print` — Вывести внутренние свойства фильтра Farrow.
- `audio\dsp\firfarrow_rrrf_push` — Добавить отсчёт в фильтр Farrow.
- `audio\dsp\firfarrow_rrrf_reset` — Сбросить внутреннее состояние фильтра Farrow.
- `audio\dsp\firfarrow_rrrf_set_delay` — Задать дробную задержку фильтра Farrow.


<a id="family-dsp-firfilt"></a>
### FIR-фильтры

- `audio\dsp\firfilt_cccf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\firfilt_cccf_copy_coefficients` — Скопировать внутренние коэффициенты во внешний буфер.
- `audio\dsp\firfilt_cccf_create` — Создать FIR-фильтр, задав массив его коэффициентов.
- `audio\dsp\firfilt_cccf_create_dc_blocker` — Создать фильтр подавления постоянной составляющей по прототипу.
- `audio\dsp\firfilt_cccf_create_firdespm` — Создать фильтр по прототипу алгоритма Parks–McClellan.
- `audio\dsp\firfilt_cccf_create_kaiser` — Создать фильтр методом оконной sinc-функции Kaiser–Bessel.
- `audio\dsp\firfilt_cccf_create_notch` — Создать режекторный фильтр по прототипу.
- `audio\dsp\firfilt_cccf_create_rect` — Создать прямоугольный фильтр с коэффициентами `h = {1, 1, …, 1}`.
- `audio\dsp\firfilt_cccf_create_rnyquist` — Создать фильтр по корневому прототипу Nyquist.
- `audio\dsp\firfilt_cccf_destroy` — Удалить фильтр и освободить всю внутреннюю память.
- `audio\dsp\firfilt_cccf_execute` — Вычислить скалярное произведение внутреннего буфера и коэффициентов фильтра.
- `audio\dsp\firfilt_cccf_execute_block` — Обработать блок отсчётов; допускается совпадение входного и выходного массивов `_x` и `_y`.
- `audio\dsp\firfilt_cccf_execute_one` — Обработать один отсчёт фильтром; эквивалентно `push()` и `execute()`.
- `audio\dsp\firfilt_cccf_freqresponse` — Вычислить комплексную частотную характеристику фильтра.
- `audio\dsp\firfilt_cccf_get_coefficients` — Получить указатель на массив коэффициентов.
- `audio\dsp\firfilt_cccf_get_length` — Получить длину фильтра — число внутренних коэффициентов.
- `audio\dsp\firfilt_cccf_get_scale` — Получить масштаб выходных данных фильтра.
- `audio\dsp\firfilt_cccf_groupdelay` — Вычислить и вернуть групповую задержку фильтра.
- `audio\dsp\firfilt_cccf_print` — Вывести сведения о фильтре в `stdout`.
- `audio\dsp\firfilt_cccf_push` — Добавить отсчёт во внутренний буфер фильтра.
- `audio\dsp\firfilt_cccf_recreate` — Пересоздать фильтр с новыми коэффициентами и, при необходимости, другой длиной.
- `audio\dsp\firfilt_cccf_reset` — Сбросить внутренний буфер фильтра.
- `audio\dsp\firfilt_cccf_set_scale` — Задать масштаб выходных данных фильтра.
- `audio\dsp\firfilt_cccf_write` — Записать блок отсчётов во внутренний буфер фильтра.
- `audio\dsp\firfilt_crcf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\firfilt_crcf_copy_coefficients` — Скопировать внутренние коэффициенты во внешний буфер.
- `audio\dsp\firfilt_crcf_create` — Создать FIR-фильтр, задав массив его коэффициентов.
- `audio\dsp\firfilt_crcf_create_dc_blocker` — Создать фильтр подавления постоянной составляющей по прототипу.
- `audio\dsp\firfilt_crcf_create_firdespm` — Создать фильтр по прототипу алгоритма Parks–McClellan.
- `audio\dsp\firfilt_crcf_create_kaiser` — Создать фильтр методом оконной sinc-функции Kaiser–Bessel.
- `audio\dsp\firfilt_crcf_create_notch` — Создать режекторный фильтр по прототипу.
- `audio\dsp\firfilt_crcf_create_rect` — Создать прямоугольный фильтр с коэффициентами `h = {1, 1, …, 1}`.
- `audio\dsp\firfilt_crcf_create_rnyquist` — Создать фильтр по корневому прототипу Nyquist.
- `audio\dsp\firfilt_crcf_destroy` — Удалить фильтр и освободить всю внутреннюю память.
- `audio\dsp\firfilt_crcf_execute` — Вычислить скалярное произведение внутреннего буфера и коэффициентов фильтра.
- `audio\dsp\firfilt_crcf_execute_block` — Обработать блок отсчётов; допускается совпадение входного и выходного массивов `_x` и `_y`.
- `audio\dsp\firfilt_crcf_execute_one` — Обработать один отсчёт фильтром; эквивалентно `push()` и `execute()`.
- `audio\dsp\firfilt_crcf_freqresponse` — Вычислить комплексную частотную характеристику фильтра.
- `audio\dsp\firfilt_crcf_get_coefficients` — Получить указатель на массив коэффициентов.
- `audio\dsp\firfilt_crcf_get_length` — Получить длину фильтра — число внутренних коэффициентов.
- `audio\dsp\firfilt_crcf_get_scale` — Получить масштаб выходных данных фильтра.
- `audio\dsp\firfilt_crcf_groupdelay` — Вычислить и вернуть групповую задержку фильтра.
- `audio\dsp\firfilt_crcf_print` — Вывести сведения о фильтре в `stdout`.
- `audio\dsp\firfilt_crcf_push` — Добавить отсчёт во внутренний буфер фильтра.
- `audio\dsp\firfilt_crcf_recreate` — Пересоздать фильтр с новыми коэффициентами и, при необходимости, другой длиной.
- `audio\dsp\firfilt_crcf_reset` — Сбросить внутренний буфер фильтра.
- `audio\dsp\firfilt_crcf_set_scale` — Задать масштаб выходных данных фильтра.
- `audio\dsp\firfilt_crcf_write` — Записать блок отсчётов во внутренний буфер фильтра.
- `audio\dsp\firfilt_rrrf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\firfilt_rrrf_copy_coefficients` — Скопировать внутренние коэффициенты во внешний буфер.
- `audio\dsp\firfilt_rrrf_create` — Создать FIR-фильтр, задав массив его коэффициентов.
- `audio\dsp\firfilt_rrrf_create_dc_blocker` — Создать фильтр подавления постоянной составляющей по прототипу.
- `audio\dsp\firfilt_rrrf_create_firdespm` — Создать фильтр по прототипу алгоритма Parks–McClellan.
- `audio\dsp\firfilt_rrrf_create_kaiser` — Создать фильтр методом оконной sinc-функции Kaiser–Bessel.
- `audio\dsp\firfilt_rrrf_create_notch` — Создать режекторный фильтр по прототипу.
- `audio\dsp\firfilt_rrrf_create_rect` — Создать прямоугольный фильтр с коэффициентами `h = {1, 1, …, 1}`.
- `audio\dsp\firfilt_rrrf_create_rnyquist` — Создать фильтр по корневому прототипу Nyquist.
- `audio\dsp\firfilt_rrrf_destroy` — Удалить фильтр и освободить всю внутреннюю память.
- `audio\dsp\firfilt_rrrf_execute` — Вычислить скалярное произведение внутреннего буфера и коэффициентов фильтра.
- `audio\dsp\firfilt_rrrf_execute_block` — Обработать блок отсчётов; допускается совпадение входного и выходного массивов `_x` и `_y`.
- `audio\dsp\firfilt_rrrf_execute_one` — Обработать один отсчёт фильтром; эквивалентно `push()` и `execute()`.
- `audio\dsp\firfilt_rrrf_freqresponse` — Вычислить комплексную частотную характеристику фильтра.
- `audio\dsp\firfilt_rrrf_get_coefficients` — Получить указатель на массив коэффициентов.
- `audio\dsp\firfilt_rrrf_get_length` — Получить длину фильтра — число внутренних коэффициентов.
- `audio\dsp\firfilt_rrrf_get_scale` — Получить масштаб выходных данных фильтра.
- `audio\dsp\firfilt_rrrf_groupdelay` — Вычислить и вернуть групповую задержку фильтра.
- `audio\dsp\firfilt_rrrf_print` — Вывести сведения о фильтре в `stdout`.
- `audio\dsp\firfilt_rrrf_push` — Добавить отсчёт во внутренний буфер фильтра.
- `audio\dsp\firfilt_rrrf_recreate` — Пересоздать фильтр с новыми коэффициентами и, при необходимости, другой длиной.
- `audio\dsp\firfilt_rrrf_reset` — Сбросить внутренний буфер фильтра.
- `audio\dsp\firfilt_rrrf_set_scale` — Задать масштаб выходных данных фильтра.
- `audio\dsp\firfilt_rrrf_write` — Записать блок отсчётов во внутренний буфер фильтра.


<a id="family-dsp-hilbert"></a>
### Преобразование Hilbert

- `audio\dsp\firhilbf_c2r_execute` — Выполнить преобразование Hilbert из комплексного сигнала в вещественный.
- `audio\dsp\firhilbf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\firhilbf_create` — Создать `firhilb` с заданной полудлиной фильтра и подавлением в полосе задерживания.
- `audio\dsp\firhilbf_decim_execute` — Выполнить преобразование Hilbert с децимацией из вещественного сигнала в комплексный.
- `audio\dsp\firhilbf_decim_execute_block` — Выполнить преобразование Hilbert с децимацией блока вещественных отсчётов в комплексные.
- `audio\dsp\firhilbf_destroy` — Удалить FIR-преобразователь Hilbert и освободить все внутренние объекты и память.
- `audio\dsp\firhilbf_interp_execute` — Выполнить интерполяцию Hilbert: из одного комплексного отсчёта получить два вещественных.
- `audio\dsp\firhilbf_interp_execute_block` — Выполнить преобразование Hilbert с интерполяцией блока комплексных отсчётов в вещественные.
- `audio\dsp\firhilbf_print` — Вывести внутренние данные FIR-преобразователя Hilbert в `stdout`.
- `audio\dsp\firhilbf_r2c_execute` — Выполнить преобразование Hilbert из вещественного сигнала в комплексный.
- `audio\dsp\firhilbf_reset` — Сбросить внутреннее состояние FIR-преобразователя Hilbert.


<a id="family-dsp-firinterp"></a>
### Интерполяция с FIR-фильтром

- `audio\dsp\firinterp_cccf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\firinterp_cccf_create` — Создать интерполятор с внешними коэффициентами.
- `audio\dsp\firinterp_cccf_create_kaiser` — Создать интерполятор по прототипу оконной sinc-функции Kaiser–Bessel.
- `audio\dsp\firinterp_cccf_create_linear` — Создать линейный интерполятор.
- `audio\dsp\firinterp_cccf_create_prototype` — Создать интерполятор по прототипу фильтра.
- `audio\dsp\firinterp_cccf_create_window` — Создать оконный интерполятор.
- `audio\dsp\firinterp_cccf_destroy` — Удалить FIR-интерполятор и освободить всю внутреннюю память.
- `audio\dsp\firinterp_cccf_execute` — По одному входному отсчёту получить `M` выходных, где `M` — коэффициент интерполяции.
- `audio\dsp\firinterp_cccf_execute_block` — Интерполировать блок входных отсчётов, увеличив частоту в `M` раз.
- `audio\dsp\firinterp_cccf_flush` — Выполнить интерполяцию с нулевым входом, например для вывода остаточного состояния.
- `audio\dsp\firinterp_cccf_get_interp_rate`
- `audio\dsp\firinterp_cccf_get_scale` — Получить масштаб выходных данных интерполятора.
- `audio\dsp\firinterp_cccf_get_sub_len` — Получить длину каждого подфильтра полифазного банка.
- `audio\dsp\firinterp_cccf_print` — Вывести внутренние свойства FIR-интерполятора в `stdout`.
- `audio\dsp\firinterp_cccf_reset`
- `audio\dsp\firinterp_cccf_set_scale` — Задать масштаб выходных данных интерполятора.
- `audio\dsp\firinterp_crcf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\firinterp_crcf_create` — Создать интерполятор с внешними коэффициентами.
- `audio\dsp\firinterp_crcf_create_kaiser` — Создать интерполятор по прототипу оконной sinc-функции Kaiser–Bessel.
- `audio\dsp\firinterp_crcf_create_linear` — Создать линейный интерполятор.
- `audio\dsp\firinterp_crcf_create_prototype` — Создать интерполятор по прототипу фильтра.
- `audio\dsp\firinterp_crcf_create_window` — Создать оконный интерполятор.
- `audio\dsp\firinterp_crcf_destroy` — Удалить FIR-интерполятор и освободить всю внутреннюю память.
- `audio\dsp\firinterp_crcf_execute` — По одному входному отсчёту получить `M` выходных, где `M` — коэффициент интерполяции.
- `audio\dsp\firinterp_crcf_execute_block` — Интерполировать блок входных отсчётов, увеличив частоту в `M` раз.
- `audio\dsp\firinterp_crcf_flush` — Выполнить интерполяцию с нулевым входом, например для вывода остаточного состояния.
- `audio\dsp\firinterp_crcf_get_interp_rate`
- `audio\dsp\firinterp_crcf_get_scale` — Получить масштаб выходных данных интерполятора.
- `audio\dsp\firinterp_crcf_get_sub_len` — Получить длину каждого подфильтра полифазного банка.
- `audio\dsp\firinterp_crcf_print` — Вывести внутренние свойства FIR-интерполятора в `stdout`.
- `audio\dsp\firinterp_crcf_reset`
- `audio\dsp\firinterp_crcf_set_scale` — Задать масштаб выходных данных интерполятора.
- `audio\dsp\firinterp_rrrf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\firinterp_rrrf_create` — Создать интерполятор с внешними коэффициентами.
- `audio\dsp\firinterp_rrrf_create_kaiser` — Создать интерполятор по прототипу оконной sinc-функции Kaiser–Bessel.
- `audio\dsp\firinterp_rrrf_create_linear` — Создать линейный интерполятор.
- `audio\dsp\firinterp_rrrf_create_prototype` — Создать интерполятор по прототипу фильтра.
- `audio\dsp\firinterp_rrrf_create_window` — Создать оконный интерполятор.
- `audio\dsp\firinterp_rrrf_destroy` — Удалить FIR-интерполятор и освободить всю внутреннюю память.
- `audio\dsp\firinterp_rrrf_execute` — По одному входному отсчёту получить `M` выходных, где `M` — коэффициент интерполяции.
- `audio\dsp\firinterp_rrrf_execute_block` — Интерполировать блок входных отсчётов, увеличив частоту в `M` раз.
- `audio\dsp\firinterp_rrrf_flush` — Выполнить интерполяцию с нулевым входом, например для вывода остаточного состояния.
- `audio\dsp\firinterp_rrrf_get_interp_rate`
- `audio\dsp\firinterp_rrrf_get_scale` — Получить масштаб выходных данных интерполятора.
- `audio\dsp\firinterp_rrrf_get_sub_len` — Получить длину каждого подфильтра полифазного банка.
- `audio\dsp\firinterp_rrrf_print` — Вывести внутренние свойства FIR-интерполятора в `stdout`.
- `audio\dsp\firinterp_rrrf_reset`
- `audio\dsp\firinterp_rrrf_set_scale` — Задать масштаб выходных данных интерполятора.


<a id="family-dsp-firpfb"></a>
### Полифазный банк фильтров

- `audio\dsp\firpfb_cccf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\firpfb_cccf_create` — Создать банк из `_num_filters` фильтров, по `_h_len/_num_filters` коэффициентов из внешнего массива в каждом.
- `audio\dsp\firpfb_cccf_create_default`
- `audio\dsp\firpfb_cccf_create_drnyquist` — Создать банк фильтров по производной корневого прототипа Nyquist.
- `audio\dsp\firpfb_cccf_create_kaiser`
- `audio\dsp\firpfb_cccf_create_rnyquist` — Создать банк FIR-фильтров по корневому прототипу Nyquist.
- `audio\dsp\firpfb_cccf_destroy` — Удалить банк FIR-фильтров, все его внутренние объекты и память.
- `audio\dsp\firpfb_cccf_execute` — Вычислить скалярное произведение внутреннего буфера и коэффициентов подфильтра `_i`.
- `audio\dsp\firpfb_cccf_execute_block` — Обработать блок отсчётов подфильтром с индексом `_i`.
- `audio\dsp\firpfb_cccf_get_scale` — Получить масштаб выходных данных фильтра.
- `audio\dsp\firpfb_cccf_print` — Вывести параметры банка FIR-фильтров в `stdout`.
- `audio\dsp\firpfb_cccf_push` — Добавить отсчёт во внутренний буфер фильтра.
- `audio\dsp\firpfb_cccf_recreate` — Пересоздать банк FIR-фильтров с новыми коэффициентами и, при необходимости, другой длиной.
- `audio\dsp\firpfb_cccf_reset` — Сбросить внутренний буфер банка FIR-фильтров.
- `audio\dsp\firpfb_cccf_set_scale` — Задать масштаб выходных данных фильтра.
- `audio\dsp\firpfb_cccf_write` — Записать блок отсчётов во внутренний буфер объекта.
- `audio\dsp\firpfb_crcf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\firpfb_crcf_create` — Создать банк из `_num_filters` фильтров, по `_h_len/_num_filters` коэффициентов из внешнего массива в каждом.
- `audio\dsp\firpfb_crcf_create_default`
- `audio\dsp\firpfb_crcf_create_drnyquist` — Создать банк фильтров по производной корневого прототипа Nyquist.
- `audio\dsp\firpfb_crcf_create_kaiser`
- `audio\dsp\firpfb_crcf_create_rnyquist` — Создать банк FIR-фильтров по корневому прототипу Nyquist.
- `audio\dsp\firpfb_crcf_destroy` — Удалить банк FIR-фильтров, все его внутренние объекты и память.
- `audio\dsp\firpfb_crcf_execute` — Вычислить скалярное произведение внутреннего буфера и коэффициентов подфильтра `_i`.
- `audio\dsp\firpfb_crcf_execute_block` — Обработать блок отсчётов подфильтром с индексом `_i`.
- `audio\dsp\firpfb_crcf_get_scale` — Получить масштаб выходных данных фильтра.
- `audio\dsp\firpfb_crcf_print` — Вывести параметры банка FIR-фильтров в `stdout`.
- `audio\dsp\firpfb_crcf_push` — Добавить отсчёт во внутренний буфер фильтра.
- `audio\dsp\firpfb_crcf_recreate` — Пересоздать банк FIR-фильтров с новыми коэффициентами и, при необходимости, другой длиной.
- `audio\dsp\firpfb_crcf_reset` — Сбросить внутренний буфер банка FIR-фильтров.
- `audio\dsp\firpfb_crcf_set_scale` — Задать масштаб выходных данных фильтра.
- `audio\dsp\firpfb_crcf_write` — Записать блок отсчётов во внутренний буфер объекта.
- `audio\dsp\firpfb_rrrf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\firpfb_rrrf_create` — Создать банк из `_num_filters` фильтров, по `_h_len/_num_filters` коэффициентов из внешнего массива в каждом.
- `audio\dsp\firpfb_rrrf_create_default`
- `audio\dsp\firpfb_rrrf_create_drnyquist` — Создать банк фильтров по производной корневого прототипа Nyquist.
- `audio\dsp\firpfb_rrrf_create_kaiser`
- `audio\dsp\firpfb_rrrf_create_rnyquist` — Создать банк FIR-фильтров по корневому прототипу Nyquist.
- `audio\dsp\firpfb_rrrf_destroy` — Удалить банк FIR-фильтров, все его внутренние объекты и память.
- `audio\dsp\firpfb_rrrf_execute` — Вычислить скалярное произведение внутреннего буфера и коэффициентов подфильтра `_i`.
- `audio\dsp\firpfb_rrrf_execute_block` — Обработать блок отсчётов подфильтром с индексом `_i`.
- `audio\dsp\firpfb_rrrf_get_scale` — Получить масштаб выходных данных фильтра.
- `audio\dsp\firpfb_rrrf_print` — Вывести параметры банка FIR-фильтров в `stdout`.
- `audio\dsp\firpfb_rrrf_push` — Добавить отсчёт во внутренний буфер фильтра.
- `audio\dsp\firpfb_rrrf_recreate` — Пересоздать банк FIR-фильтров с новыми коэффициентами и, при необходимости, другой длиной.
- `audio\dsp\firpfb_rrrf_reset` — Сбросить внутренний буфер банка FIR-фильтров.
- `audio\dsp\firpfb_rrrf_set_scale` — Задать масштаб выходных данных фильтра.
- `audio\dsp\firpfb_rrrf_write` — Записать блок отсчётов во внутренний буфер объекта.


<a id="family-dsp-firpfbch"></a>
### Разделение и объединение каналов

- `audio\dsp\firpfbch2_crcf_copy` — Рекурсивно скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\firpfbch2_crcf_create` — Создать `firpfbch2` с внешними коэффициентами фильтра-прототипа.
- `audio\dsp\firpfbch2_crcf_create_kaiser` — Создать `firpfbch2` по прототипу с окном Kaiser.
- `audio\dsp\firpfbch2_crcf_destroy` — Удалить `firpfbch2` и освободить внутреннюю память.
- `audio\dsp\firpfbch2_crcf_execute`
- `audio\dsp\firpfbch2_crcf_get_M` — Получить число каналов `M`.
- `audio\dsp\firpfbch2_crcf_get_m` — Получить полудлину фильтра-прототипа `m`.
- `audio\dsp\firpfbch2_crcf_get_type` — Получить тип: `LIQUID_ANALYZER` или `LIQUID_SYNTHESIZER`.
- `audio\dsp\firpfbch2_crcf_print` — Вывести внутренние данные `firpfbch2`.
- `audio\dsp\firpfbch2_crcf_reset` — Сбросить внутреннее состояние `firpfbch2`.
- `audio\dsp\firpfbch_cccf_analyzer_execute` — Применить банк фильтров к блоку отсчётов в режиме анализа.
- `audio\dsp\firpfbch_cccf_create` — Создать разделитель каналов на полифазном FIR-фильтре с внешними коэффициентами.
- `audio\dsp\firpfbch_cccf_create_kaiser`
- `audio\dsp\firpfbch_cccf_create_rnyquist`
- `audio\dsp\firpfbch_cccf_destroy`
- `audio\dsp\firpfbch_cccf_print` — Вывести внутренние параметры `firpfbch` в `stdout`.
- `audio\dsp\firpfbch_cccf_reset` — Сбросить внутреннее состояние `firpfbch`.
- `audio\dsp\firpfbch_cccf_synthesizer_execute` — Применить банк фильтров к блоку отсчётов в режиме синтеза.
- `audio\dsp\firpfbch_crcf_analyzer_execute` — Применить банк фильтров к блоку отсчётов в режиме анализа.
- `audio\dsp\firpfbch_crcf_create` — Создать разделитель каналов на полифазном FIR-фильтре с внешними коэффициентами.
- `audio\dsp\firpfbch_crcf_create_kaiser`
- `audio\dsp\firpfbch_crcf_create_rnyquist`
- `audio\dsp\firpfbch_crcf_destroy`
- `audio\dsp\firpfbch_crcf_print` — Вывести внутренние параметры `firpfbch` в `stdout`.
- `audio\dsp\firpfbch_crcf_reset` — Сбросить внутреннее состояние `firpfbch`.
- `audio\dsp\firpfbch_crcf_synthesizer_execute` — Применить банк фильтров к блоку отсчётов в режиме синтеза.


<a id="family-dsp-firpfbchr"></a>
### Банк каналов с рациональным отношением частот

- `audio\dsp\firpfbchr_crcf_create`
- `audio\dsp\firpfbchr_crcf_create_kaiser`
- `audio\dsp\firpfbchr_crcf_destroy` — Удалить `firpfbchr` и освободить внутреннюю память.
- `audio\dsp\firpfbchr_crcf_execute` — Разделить каналы банком фильтров, записав комплексные базовые отсчёты каждого канала в выходной массив.
- `audio\dsp\firpfbchr_crcf_get_M`
- `audio\dsp\firpfbchr_crcf_get_P`
- `audio\dsp\firpfbchr_crcf_get_decim_rate`
- `audio\dsp\firpfbchr_crcf_get_m` — Получить полудлину фильтра-прототипа разделителя каналов.
- `audio\dsp\firpfbchr_crcf_get_num_channels`
- `audio\dsp\firpfbchr_crcf_print` — Вывести внутренние данные `firpfbchr` в `stdout`.
- `audio\dsp\firpfbchr_crcf_push` — Добавить буфер отсчётов в банк фильтров.
- `audio\dsp\firpfbchr_crcf_reset` — Сбросить внутреннее состояние и буферы `firpfbchr`.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
