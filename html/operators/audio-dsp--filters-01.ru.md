# Фильтры — 1

Фильтры — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `_h`, `_h_len`, `_n` | Коэффициенты FIR и длина/порядок проектируемого фильтра согласно выбранной функции. |
| `_num_bands`, `_bands` | Число частотных полос и пары их нормированных границ. |
| `_z`, `_p`, `_k`, `_za`, `_pa`, `_ka` | Нули, полюса и коэффициент усиления; массивы предназначены для входного либо построенного представления фильтра. |
| `_b`, `_a` | Коэффициенты числителя и знаменателя передаточной функции. |
| `_fc`, `_as` | Частота/полоса нормированы к частоте дискретизации; подавление `_as`/`_As` и неравномерность `_ap` задаются в dB. |
| `_ep`, `_es` | Параметры неравномерности/подавления аналогового прототипа. |

- [`audio\dsp\bessel_azpkf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22924)
- [`audio\dsp\bilinear_nd`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22939) — Вычислить билинейное z-преобразование через полиномиальные разложения числителя и знаменателя.
- [`audio\dsp\bilinear_zpkf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22957) — Преобразовать аналоговое представление нулей, полюсов и усиления в дискретное билинейным z-преобразованием.
- [`audio\dsp\butter_azpkf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23650) — Вычислить аналоговые нули, полюса и усиление выбранного типа фильтра.
- [`audio\dsp\cheby1_azpkf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24236)
- [`audio\dsp\cheby2_azpkf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24252)
- [`audio\dsp\ellip_azpkf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26314)
- [`audio\dsp\estimate_req_filter_As`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27255) — Оценить подавление фильтра в полосе задерживания.
- [`audio\dsp\estimate_req_filter_df`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27268) — Оценить ширину переходной полосы фильтра.
- [`audio\dsp\estimate_req_filter_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27281) — Оценить требуемую длину фильтра.
- [`audio\dsp\fir_group_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28339) — Вычислить групповую задержку FIR-фильтра.
- [`audio\dsp\firdespm_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28872) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firdespm_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28884)
- [`audio\dsp\firdespm_create_callback`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28902) — Создать объект проектирования FIR-фильтра с пользовательским callback.
- [`audio\dsp\firdespm_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28919)
- [`audio\dsp\firdespm_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28931) — Рассчитать фильтр и сохранить коэффициенты в `_h`.
- [`audio\dsp\firdespm_lowpass`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28944) — Рассчитать простой фильтр нижних частот.
- [`audio\dsp\firdespm_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28960) — Вывести внутренние данные проектировщика FIR-фильтра.
- [`audio\dsp\firdespm_run`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28972) — Рассчитать фильтр, выполнив полный цикл создания и удаления рабочего объекта.
- [`audio\dsp\iir_group_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34176) — Вычислить групповую задержку IIR-фильтра.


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

- [`audio\dsp\firdecim_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28353) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firdecim_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28365) — Создать дециматор с внешними коэффициентами.
- [`audio\dsp\firdecim_cccf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28379) — Создать дециматор по прототипу оконной sinc-функции Kaiser–Bessel.
- [`audio\dsp\firdecim_cccf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28393) — Создать дециматор по прототипу фильтра.
- [`audio\dsp\firdecim_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28409) — Удалить дециматор и освободить всю внутреннюю память.
- [`audio\dsp\firdecim_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28421) — Выполнить децимацию `_M` входных отсчётов.
- [`audio\dsp\firdecim_cccf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28435) — Выполнить децимацию блока из `_n*_M` входных отсчётов.
- [`audio\dsp\firdecim_cccf_freqresp`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28450) — Вычислить комплексную частотную характеристику дециматора `H` на частоте `f_c` по коэффициентам фильтра-прототипа.
- [`audio\dsp\firdecim_cccf_get_decim_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28464) — Получить целочисленный коэффициент децимации.
- [`audio\dsp\firdecim_cccf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28476) — Получить масштаб выходных данных дециматора.
- [`audio\dsp\firdecim_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28489) — Вывести свойства дециматора в `stdout`.
- [`audio\dsp\firdecim_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28501) — Сбросить внутреннее состояние дециматора.
- [`audio\dsp\firdecim_cccf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28513) — Задать масштаб выходных данных дециматора.
- [`audio\dsp\firdecim_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28526) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firdecim_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28538) — Создать дециматор с внешними коэффициентами.
- [`audio\dsp\firdecim_crcf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28552) — Создать дециматор по прототипу оконной sinc-функции Kaiser–Bessel.
- [`audio\dsp\firdecim_crcf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28566) — Создать дециматор по прототипу фильтра.
- [`audio\dsp\firdecim_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28582) — Удалить дециматор и освободить всю внутреннюю память.
- [`audio\dsp\firdecim_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28594) — Выполнить децимацию `_M` входных отсчётов.
- [`audio\dsp\firdecim_crcf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28608) — Выполнить децимацию блока из `_n*_M` входных отсчётов.
- [`audio\dsp\firdecim_crcf_freqresp`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28623) — Вычислить комплексную частотную характеристику дециматора `H` на частоте `f_c` по коэффициентам фильтра-прототипа.
- [`audio\dsp\firdecim_crcf_get_decim_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28637) — Получить целочисленный коэффициент децимации.
- [`audio\dsp\firdecim_crcf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28649) — Получить масштаб выходных данных дециматора.
- [`audio\dsp\firdecim_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28662) — Вывести свойства дециматора в `stdout`.
- [`audio\dsp\firdecim_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28674) — Сбросить внутреннее состояние дециматора.
- [`audio\dsp\firdecim_crcf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28686) — Задать масштаб выходных данных дециматора.
- [`audio\dsp\firdecim_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28699) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firdecim_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28711) — Создать дециматор с внешними коэффициентами.
- [`audio\dsp\firdecim_rrrf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28725) — Создать дециматор по прототипу оконной sinc-функции Kaiser–Bessel.
- [`audio\dsp\firdecim_rrrf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28739) — Создать дециматор по прототипу фильтра.
- [`audio\dsp\firdecim_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28755) — Удалить дециматор и освободить всю внутреннюю память.
- [`audio\dsp\firdecim_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28767) — Выполнить децимацию `_M` входных отсчётов.
- [`audio\dsp\firdecim_rrrf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28781) — Выполнить децимацию блока из `_n*_M` входных отсчётов.
- [`audio\dsp\firdecim_rrrf_freqresp`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28796) — Вычислить комплексную частотную характеристику дециматора `H` на частоте `f_c` по коэффициентам фильтра-прототипа.
- [`audio\dsp\firdecim_rrrf_get_decim_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28810) — Получить целочисленный коэффициент децимации.
- [`audio\dsp\firdecim_rrrf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28822) — Получить масштаб выходных данных дециматора.
- [`audio\dsp\firdecim_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28835) — Вывести свойства дециматора в `stdout`.
- [`audio\dsp\firdecim_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28847) — Сбросить внутреннее состояние дециматора.
- [`audio\dsp\firdecim_rrrf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28859) — Задать масштаб выходных данных дециматора.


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

- [`audio\dsp\firfarrow_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28991)
- [`audio\dsp\firfarrow_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29006) — Удалить фильтр Farrow и освободить всю внутреннюю память.
- [`audio\dsp\firfarrow_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29018) — Вычислить внутреннее скалярное произведение фильтра Farrow.
- [`audio\dsp\firfarrow_crcf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29031) — Обработать блок отсчётов фильтром Farrow.
- [`audio\dsp\firfarrow_crcf_freqresponse`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29046) — Вычислить комплексную частотную характеристику.
- [`audio\dsp\firfarrow_crcf_get_coefficients`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29060) — Получить коэффициенты фильтра Farrow.
- [`audio\dsp\firfarrow_crcf_get_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29073) — Получить число коэффициентов фильтра Farrow.
- [`audio\dsp\firfarrow_crcf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29085) — Вычислить групповую задержку в отсчётах.
- [`audio\dsp\firfarrow_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29098) — Вывести внутренние свойства фильтра Farrow.
- [`audio\dsp\firfarrow_crcf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29110) — Добавить отсчёт в фильтр Farrow.
- [`audio\dsp\firfarrow_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29123) — Сбросить внутреннее состояние фильтра Farrow.
- [`audio\dsp\firfarrow_crcf_set_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29135) — Задать дробную задержку фильтра Farrow.
- [`audio\dsp\firfarrow_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29148)
- [`audio\dsp\firfarrow_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29163) — Удалить фильтр Farrow и освободить всю внутреннюю память.
- [`audio\dsp\firfarrow_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29175) — Вычислить внутреннее скалярное произведение фильтра Farrow.
- [`audio\dsp\firfarrow_rrrf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29188) — Обработать блок отсчётов фильтром Farrow.
- [`audio\dsp\firfarrow_rrrf_freqresponse`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29203) — Вычислить комплексную частотную характеристику.
- [`audio\dsp\firfarrow_rrrf_get_coefficients`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29217) — Получить коэффициенты фильтра Farrow.
- [`audio\dsp\firfarrow_rrrf_get_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29230) — Получить число коэффициентов фильтра Farrow.
- [`audio\dsp\firfarrow_rrrf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29242) — Вычислить групповую задержку в отсчётах.
- [`audio\dsp\firfarrow_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29255) — Вывести внутренние свойства фильтра Farrow.
- [`audio\dsp\firfarrow_rrrf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29267) — Добавить отсчёт в фильтр Farrow.
- [`audio\dsp\firfarrow_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29280) — Сбросить внутреннее состояние фильтра Farrow.
- [`audio\dsp\firfarrow_rrrf_set_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29292) — Задать дробную задержку фильтра Farrow.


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

- [`audio\dsp\firfilt_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29305) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firfilt_cccf_copy_coefficients`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29317) — Скопировать внутренние коэффициенты во внешний буфер.
- [`audio\dsp\firfilt_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29330) — Создать FIR-фильтр, задав массив его коэффициентов.
- [`audio\dsp\firfilt_cccf_create_dc_blocker`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29343) — Создать фильтр подавления постоянной составляющей по прототипу.
- [`audio\dsp\firfilt_cccf_create_firdespm`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29356) — Создать фильтр по прототипу алгоритма Parks–McClellan.
- [`audio\dsp\firfilt_cccf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29370) — Создать фильтр методом оконной sinc-функции Kaiser–Bessel.
- [`audio\dsp\firfilt_cccf_create_notch`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29385) — Создать режекторный фильтр по прототипу.
- [`audio\dsp\firfilt_cccf_create_rect`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29399) — Создать прямоугольный фильтр с коэффициентами `h = {1, 1, …, 1}`.
- [`audio\dsp\firfilt_cccf_create_rnyquist`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29411) — Создать фильтр по корневому прототипу Nyquist.
- [`audio\dsp\firfilt_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29427) — Удалить фильтр и освободить всю внутреннюю память.
- [`audio\dsp\firfilt_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29439) — Вычислить скалярное произведение внутреннего буфера и коэффициентов фильтра.
- [`audio\dsp\firfilt_cccf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29452) — Обработать блок отсчётов; допускается совпадение входного и выходного массивов `_x` и `_y`.
- [`audio\dsp\firfilt_cccf_execute_one`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29467) — Обработать один отсчёт фильтром; эквивалентно `push()` и `execute()`.
- [`audio\dsp\firfilt_cccf_freqresponse`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29481) — Вычислить комплексную частотную характеристику фильтра.
- [`audio\dsp\firfilt_cccf_get_coefficients`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29495) — Получить указатель на массив коэффициентов.
- [`audio\dsp\firfilt_cccf_get_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29507) — Получить длину фильтра — число внутренних коэффициентов.
- [`audio\dsp\firfilt_cccf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29519) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\firfilt_cccf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29532) — Вычислить и вернуть групповую задержку фильтра.
- [`audio\dsp\firfilt_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29545) — Вывести сведения о фильтре в `stdout`.
- [`audio\dsp\firfilt_cccf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29557) — Добавить отсчёт во внутренний буфер фильтра.
- [`audio\dsp\firfilt_cccf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29570) — Пересоздать фильтр с новыми коэффициентами и, при необходимости, другой длиной.
- [`audio\dsp\firfilt_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29584) — Сбросить внутренний буфер фильтра.
- [`audio\dsp\firfilt_cccf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29596) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\firfilt_cccf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29609) — Записать блок отсчётов во внутренний буфер фильтра.
- [`audio\dsp\firfilt_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29623) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firfilt_crcf_copy_coefficients`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29635) — Скопировать внутренние коэффициенты во внешний буфер.
- [`audio\dsp\firfilt_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29648) — Создать FIR-фильтр, задав массив его коэффициентов.
- [`audio\dsp\firfilt_crcf_create_dc_blocker`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29661) — Создать фильтр подавления постоянной составляющей по прототипу.
- [`audio\dsp\firfilt_crcf_create_firdespm`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29674) — Создать фильтр по прототипу алгоритма Parks–McClellan.
- [`audio\dsp\firfilt_crcf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29688) — Создать фильтр методом оконной sinc-функции Kaiser–Bessel.
- [`audio\dsp\firfilt_crcf_create_notch`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29703) — Создать режекторный фильтр по прототипу.
- [`audio\dsp\firfilt_crcf_create_rect`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29717) — Создать прямоугольный фильтр с коэффициентами `h = {1, 1, …, 1}`.
- [`audio\dsp\firfilt_crcf_create_rnyquist`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29729) — Создать фильтр по корневому прототипу Nyquist.
- [`audio\dsp\firfilt_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29745) — Удалить фильтр и освободить всю внутреннюю память.
- [`audio\dsp\firfilt_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29757) — Вычислить скалярное произведение внутреннего буфера и коэффициентов фильтра.
- [`audio\dsp\firfilt_crcf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29770) — Обработать блок отсчётов; допускается совпадение входного и выходного массивов `_x` и `_y`.
- [`audio\dsp\firfilt_crcf_execute_one`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29785) — Обработать один отсчёт фильтром; эквивалентно `push()` и `execute()`.
- [`audio\dsp\firfilt_crcf_freqresponse`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29799) — Вычислить комплексную частотную характеристику фильтра.
- [`audio\dsp\firfilt_crcf_get_coefficients`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29813) — Получить указатель на массив коэффициентов.
- [`audio\dsp\firfilt_crcf_get_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29825) — Получить длину фильтра — число внутренних коэффициентов.
- [`audio\dsp\firfilt_crcf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29837) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\firfilt_crcf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29850) — Вычислить и вернуть групповую задержку фильтра.
- [`audio\dsp\firfilt_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29863) — Вывести сведения о фильтре в `stdout`.
- [`audio\dsp\firfilt_crcf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29875) — Добавить отсчёт во внутренний буфер фильтра.
- [`audio\dsp\firfilt_crcf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29888) — Пересоздать фильтр с новыми коэффициентами и, при необходимости, другой длиной.
- [`audio\dsp\firfilt_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29902) — Сбросить внутренний буфер фильтра.
- [`audio\dsp\firfilt_crcf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29914) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\firfilt_crcf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29927) — Записать блок отсчётов во внутренний буфер фильтра.
- [`audio\dsp\firfilt_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29941) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firfilt_rrrf_copy_coefficients`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29953) — Скопировать внутренние коэффициенты во внешний буфер.
- [`audio\dsp\firfilt_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29966) — Создать FIR-фильтр, задав массив его коэффициентов.
- [`audio\dsp\firfilt_rrrf_create_dc_blocker`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29979) — Создать фильтр подавления постоянной составляющей по прототипу.
- [`audio\dsp\firfilt_rrrf_create_firdespm`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29992) — Создать фильтр по прототипу алгоритма Parks–McClellan.
- [`audio\dsp\firfilt_rrrf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30006) — Создать фильтр методом оконной sinc-функции Kaiser–Bessel.
- [`audio\dsp\firfilt_rrrf_create_notch`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30021) — Создать режекторный фильтр по прототипу.
- [`audio\dsp\firfilt_rrrf_create_rect`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30035) — Создать прямоугольный фильтр с коэффициентами `h = {1, 1, …, 1}`.
- [`audio\dsp\firfilt_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30047) — Создать фильтр по корневому прототипу Nyquist.
- [`audio\dsp\firfilt_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30063) — Удалить фильтр и освободить всю внутреннюю память.
- [`audio\dsp\firfilt_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30075) — Вычислить скалярное произведение внутреннего буфера и коэффициентов фильтра.
- [`audio\dsp\firfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30088) — Обработать блок отсчётов; допускается совпадение входного и выходного массивов `_x` и `_y`.
- [`audio\dsp\firfilt_rrrf_execute_one`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30103) — Обработать один отсчёт фильтром; эквивалентно `push()` и `execute()`.
- [`audio\dsp\firfilt_rrrf_freqresponse`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30117) — Вычислить комплексную частотную характеристику фильтра.
- [`audio\dsp\firfilt_rrrf_get_coefficients`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30131) — Получить указатель на массив коэффициентов.
- [`audio\dsp\firfilt_rrrf_get_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30143) — Получить длину фильтра — число внутренних коэффициентов.
- [`audio\dsp\firfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30155) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\firfilt_rrrf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30168) — Вычислить и вернуть групповую задержку фильтра.
- [`audio\dsp\firfilt_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30181) — Вывести сведения о фильтре в `stdout`.
- [`audio\dsp\firfilt_rrrf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30193) — Добавить отсчёт во внутренний буфер фильтра.
- [`audio\dsp\firfilt_rrrf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30206) — Пересоздать фильтр с новыми коэффициентами и, при необходимости, другой длиной.
- [`audio\dsp\firfilt_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30220) — Сбросить внутренний буфер фильтра.
- [`audio\dsp\firfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30232) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\firfilt_rrrf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30245) — Записать блок отсчётов во внутренний буфер фильтра.


<a id="family-dsp-hilbert"></a>
### Преобразование Hilbert

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Hilbert-decimator: `2×_n` вещественных входных отсчётов → `_n` комплексных. Interpolator: `_n` комплексных → `2×_n` вещественных. |
| `_y0`, `_y1` | Два вещественных выхода `c2r`: сохраняют нижнюю и верхнюю боковые полосы. |
| `_m`, `_as` | Полудлина FIR либо тип IIR-прототипа; подавление/неравномерность задаются в dB. |

- [`audio\dsp\firhilbf_c2r_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30259) — Выполнить преобразование Hilbert из комплексного сигнала в вещественный.
- [`audio\dsp\firhilbf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30274) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firhilbf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30286) — Создать `firhilb` с заданной полудлиной фильтра и подавлением в полосе задерживания.
- [`audio\dsp\firhilbf_decim_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30299) — Выполнить преобразование Hilbert с децимацией из вещественного сигнала в комплексный.
- [`audio\dsp\firhilbf_decim_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30313) — Выполнить преобразование Hilbert с децимацией блока вещественных отсчётов в комплексные.
- [`audio\dsp\firhilbf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30328) — Удалить FIR-преобразователь Hilbert и освободить все внутренние объекты и память.
- [`audio\dsp\firhilbf_interp_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30340) — Выполнить интерполяцию Hilbert: из одного комплексного отсчёта получить два вещественных.
- [`audio\dsp\firhilbf_interp_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30354) — Выполнить преобразование Hilbert с интерполяцией блока комплексных отсчётов в вещественные.
- [`audio\dsp\firhilbf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30369) — Вывести внутренние данные FIR-преобразователя Hilbert в `stdout`.
- [`audio\dsp\firhilbf_r2c_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30381) — Выполнить преобразование Hilbert из вещественного сигнала в комплексный.
- [`audio\dsp\firhilbf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30395) — Сбросить внутреннее состояние FIR-преобразователя Hilbert.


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

- [`audio\dsp\firinterp_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30407) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firinterp_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30419) — Создать интерполятор с внешними коэффициентами.
- [`audio\dsp\firinterp_cccf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30433) — Создать интерполятор по прототипу оконной sinc-функции Kaiser–Bessel.
- [`audio\dsp\firinterp_cccf_create_linear`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30447) — Создать линейный интерполятор.
- [`audio\dsp\firinterp_cccf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30459) — Создать интерполятор по прототипу фильтра.
- [`audio\dsp\firinterp_cccf_create_window`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30475) — Создать оконный интерполятор.
- [`audio\dsp\firinterp_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30488) — Удалить FIR-интерполятор и освободить всю внутреннюю память.
- [`audio\dsp\firinterp_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30500) — По одному входному отсчёту получить `M` выходных, где `M` — коэффициент интерполяции.
- [`audio\dsp\firinterp_cccf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30514) — Интерполировать блок входных отсчётов, увеличив частоту в `M` раз.
- [`audio\dsp\firinterp_cccf_flush`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30529) — Выполнить интерполяцию с нулевым входом, например для вывода остаточного состояния.
- [`audio\dsp\firinterp_cccf_get_interp_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30542)
- [`audio\dsp\firinterp_cccf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30554) — Получить масштаб выходных данных интерполятора.
- [`audio\dsp\firinterp_cccf_get_sub_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30567) — Получить длину каждого подфильтра полифазного банка.
- [`audio\dsp\firinterp_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30579) — Вывести внутренние свойства FIR-интерполятора в `stdout`.
- [`audio\dsp\firinterp_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30591)
- [`audio\dsp\firinterp_cccf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30603) — Задать масштаб выходных данных интерполятора.
- [`audio\dsp\firinterp_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30616) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firinterp_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30628) — Создать интерполятор с внешними коэффициентами.
- [`audio\dsp\firinterp_crcf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30642) — Создать интерполятор по прототипу оконной sinc-функции Kaiser–Bessel.
- [`audio\dsp\firinterp_crcf_create_linear`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30656) — Создать линейный интерполятор.
- [`audio\dsp\firinterp_crcf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30668) — Создать интерполятор по прототипу фильтра.
- [`audio\dsp\firinterp_crcf_create_window`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30684) — Создать оконный интерполятор.
- [`audio\dsp\firinterp_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30697) — Удалить FIR-интерполятор и освободить всю внутреннюю память.
- [`audio\dsp\firinterp_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30709) — По одному входному отсчёту получить `M` выходных, где `M` — коэффициент интерполяции.
- [`audio\dsp\firinterp_crcf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30723) — Интерполировать блок входных отсчётов, увеличив частоту в `M` раз.
- [`audio\dsp\firinterp_crcf_flush`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30738) — Выполнить интерполяцию с нулевым входом, например для вывода остаточного состояния.
- [`audio\dsp\firinterp_crcf_get_interp_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30751)
- [`audio\dsp\firinterp_crcf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30763) — Получить масштаб выходных данных интерполятора.
- [`audio\dsp\firinterp_crcf_get_sub_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30776) — Получить длину каждого подфильтра полифазного банка.
- [`audio\dsp\firinterp_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30788) — Вывести внутренние свойства FIR-интерполятора в `stdout`.
- [`audio\dsp\firinterp_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30800)
- [`audio\dsp\firinterp_crcf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30812) — Задать масштаб выходных данных интерполятора.
- [`audio\dsp\firinterp_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30825) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firinterp_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30837) — Создать интерполятор с внешними коэффициентами.
- [`audio\dsp\firinterp_rrrf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30851) — Создать интерполятор по прототипу оконной sinc-функции Kaiser–Bessel.
- [`audio\dsp\firinterp_rrrf_create_linear`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30865) — Создать линейный интерполятор.
- [`audio\dsp\firinterp_rrrf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30877) — Создать интерполятор по прототипу фильтра.
- [`audio\dsp\firinterp_rrrf_create_window`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30893) — Создать оконный интерполятор.
- [`audio\dsp\firinterp_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30906) — Удалить FIR-интерполятор и освободить всю внутреннюю память.
- [`audio\dsp\firinterp_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30918) — По одному входному отсчёту получить `M` выходных, где `M` — коэффициент интерполяции.
- [`audio\dsp\firinterp_rrrf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30932) — Интерполировать блок входных отсчётов, увеличив частоту в `M` раз.
- [`audio\dsp\firinterp_rrrf_flush`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30947) — Выполнить интерполяцию с нулевым входом, например для вывода остаточного состояния.
- [`audio\dsp\firinterp_rrrf_get_interp_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30960)
- [`audio\dsp\firinterp_rrrf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30972) — Получить масштаб выходных данных интерполятора.
- [`audio\dsp\firinterp_rrrf_get_sub_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30985) — Получить длину каждого подфильтра полифазного банка.
- [`audio\dsp\firinterp_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30997) — Вывести внутренние свойства FIR-интерполятора в `stdout`.
- [`audio\dsp\firinterp_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31009)
- [`audio\dsp\firinterp_rrrf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31021) — Задать масштаб выходных данных интерполятора.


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

- [`audio\dsp\firpfb_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31034) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firpfb_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31046) — Создать банк из `_num_filters` фильтров, по `_h_len/_num_filters` коэффициентов из внешнего массива в каждом.
- [`audio\dsp\firpfb_cccf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31060)
- [`audio\dsp\firpfb_cccf_create_drnyquist`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31073) — Создать банк фильтров по производной корневого прототипа Nyquist.
- [`audio\dsp\firpfb_cccf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31089)
- [`audio\dsp\firpfb_cccf_create_rnyquist`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31104) — Создать банк FIR-фильтров по корневому прототипу Nyquist.
- [`audio\dsp\firpfb_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31120) — Удалить банк FIR-фильтров, все его внутренние объекты и память.
- [`audio\dsp\firpfb_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31132) — Вычислить скалярное произведение внутреннего буфера и коэффициентов подфильтра `_i`.
- [`audio\dsp\firpfb_cccf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31146) — Обработать блок отсчётов подфильтром с индексом `_i`.
- [`audio\dsp\firpfb_cccf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31162) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\firpfb_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31175) — Вывести параметры банка FIR-фильтров в `stdout`.
- [`audio\dsp\firpfb_cccf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31187) — Добавить отсчёт во внутренний буфер фильтра.
- [`audio\dsp\firpfb_cccf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31200) — Пересоздать банк FIR-фильтров с новыми коэффициентами и, при необходимости, другой длиной.
- [`audio\dsp\firpfb_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31215) — Сбросить внутренний буфер банка FIR-фильтров.
- [`audio\dsp\firpfb_cccf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31227) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\firpfb_cccf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31240) — Записать блок отсчётов во внутренний буфер объекта.
- [`audio\dsp\firpfb_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31254) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firpfb_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31266) — Создать банк из `_num_filters` фильтров, по `_h_len/_num_filters` коэффициентов из внешнего массива в каждом.
- [`audio\dsp\firpfb_crcf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31280)
- [`audio\dsp\firpfb_crcf_create_drnyquist`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31293) — Создать банк фильтров по производной корневого прототипа Nyquist.
- [`audio\dsp\firpfb_crcf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31309)
- [`audio\dsp\firpfb_crcf_create_rnyquist`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31324) — Создать банк FIR-фильтров по корневому прототипу Nyquist.
- [`audio\dsp\firpfb_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31340) — Удалить банк FIR-фильтров, все его внутренние объекты и память.
- [`audio\dsp\firpfb_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31352) — Вычислить скалярное произведение внутреннего буфера и коэффициентов подфильтра `_i`.
- [`audio\dsp\firpfb_crcf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31366) — Обработать блок отсчётов подфильтром с индексом `_i`.
- [`audio\dsp\firpfb_crcf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31382) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\firpfb_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31395) — Вывести параметры банка FIR-фильтров в `stdout`.
- [`audio\dsp\firpfb_crcf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31407) — Добавить отсчёт во внутренний буфер фильтра.
- [`audio\dsp\firpfb_crcf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31420) — Пересоздать банк FIR-фильтров с новыми коэффициентами и, при необходимости, другой длиной.
- [`audio\dsp\firpfb_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31435) — Сбросить внутренний буфер банка FIR-фильтров.
- [`audio\dsp\firpfb_crcf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31447) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\firpfb_crcf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31460) — Записать блок отсчётов во внутренний буфер объекта.
- [`audio\dsp\firpfb_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31474) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firpfb_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31486) — Создать банк из `_num_filters` фильтров, по `_h_len/_num_filters` коэффициентов из внешнего массива в каждом.
- [`audio\dsp\firpfb_rrrf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31500)
- [`audio\dsp\firpfb_rrrf_create_drnyquist`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31513) — Создать банк фильтров по производной корневого прототипа Nyquist.
- [`audio\dsp\firpfb_rrrf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31529)
- [`audio\dsp\firpfb_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31544) — Создать банк FIR-фильтров по корневому прототипу Nyquist.
- [`audio\dsp\firpfb_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31560) — Удалить банк FIR-фильтров, все его внутренние объекты и память.
- [`audio\dsp\firpfb_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31572) — Вычислить скалярное произведение внутреннего буфера и коэффициентов подфильтра `_i`.
- [`audio\dsp\firpfb_rrrf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31586) — Обработать блок отсчётов подфильтром с индексом `_i`.
- [`audio\dsp\firpfb_rrrf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31602) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\firpfb_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31615) — Вывести параметры банка FIR-фильтров в `stdout`.
- [`audio\dsp\firpfb_rrrf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31627) — Добавить отсчёт во внутренний буфер фильтра.
- [`audio\dsp\firpfb_rrrf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31640) — Пересоздать банк FIR-фильтров с новыми коэффициентами и, при необходимости, другой длиной.
- [`audio\dsp\firpfb_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31655) — Сбросить внутренний буфер банка FIR-фильтров.
- [`audio\dsp\firpfb_rrrf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31667) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\firpfb_rrrf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31680) — Записать блок отсчётов во внутренний буфер объекта.


<a id="family-dsp-firpfbch"></a>
### Разделение и объединение каналов

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_M`, `_m` | Число каналов и полудлина прототипа фильтра. |
| `_x`, `_y` | Буферы анализа/синтеза каналов. Для `firpfbch` блок содержит M отсчётов; у `firpfbch2` одна сторона содержит M/2, другая M. |
| `_h`, `_p` | `_p` — число коэффициентов на канал; `_h` содержит `_M × _p` коэффициентов прототипа. |
| `_type`, `_ftype`, `_beta`, `_As` | Режим анализа/синтеза, тип прототипа, roll-off и подавление в dB. |

- [`audio\dsp\firpfbch2_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31694) — Рекурсивно скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firpfbch2_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31706) — Создать `firpfbch2` с внешними коэффициентами фильтра-прототипа.
- [`audio\dsp\firpfbch2_crcf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31721) — Создать `firpfbch2` по прототипу с окном Kaiser.
- [`audio\dsp\firpfbch2_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31736) — Удалить `firpfbch2` и освободить внутреннюю память.
- [`audio\dsp\firpfbch2_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31748)
- [`audio\dsp\firpfbch2_crcf_get_M`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31762) — Получить число каналов `M`.
- [`audio\dsp\firpfbch2_crcf_get_m`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31774) — Получить полудлину фильтра-прототипа `m`.
- [`audio\dsp\firpfbch2_crcf_get_type`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31786) — Получить тип: `LIQUID_ANALYZER` или `LIQUID_SYNTHESIZER`.
- [`audio\dsp\firpfbch2_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31798) — Вывести внутренние данные `firpfbch2`.
- [`audio\dsp\firpfbch2_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31810) — Сбросить внутреннее состояние `firpfbch2`.
- [`audio\dsp\firpfbch_cccf_analyzer_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31822) — Применить банк фильтров к блоку отсчётов в режиме анализа.
- [`audio\dsp\firpfbch_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31836) — Создать разделитель каналов на полифазном FIR-фильтре с внешними коэффициентами.
- [`audio\dsp\firpfbch_cccf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31851)
- [`audio\dsp\firpfbch_cccf_create_rnyquist`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31866)
- [`audio\dsp\firpfbch_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31882)
- [`audio\dsp\firpfbch_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31894) — Вывести внутренние параметры `firpfbch` в `stdout`.
- [`audio\dsp\firpfbch_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31906) — Сбросить внутреннее состояние `firpfbch`.
- [`audio\dsp\firpfbch_cccf_synthesizer_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31918) — Применить банк фильтров к блоку отсчётов в режиме синтеза.
- [`audio\dsp\firpfbch_crcf_analyzer_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31932) — Применить банк фильтров к блоку отсчётов в режиме анализа.
- [`audio\dsp\firpfbch_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31946) — Создать разделитель каналов на полифазном FIR-фильтре с внешними коэффициентами.
- [`audio\dsp\firpfbch_crcf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31961)
- [`audio\dsp\firpfbch_crcf_create_rnyquist`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31976)
- [`audio\dsp\firpfbch_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31992)
- [`audio\dsp\firpfbch_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32004) — Вывести внутренние параметры `firpfbch` в `stdout`.
- [`audio\dsp\firpfbch_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32016) — Сбросить внутреннее состояние `firpfbch`.
- [`audio\dsp\firpfbch_crcf_synthesizer_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32028) — Применить банк фильтров к блоку отсчётов в режиме синтеза.


<a id="family-dsp-firpfbchr"></a>
### Банк каналов с рациональным отношением частот

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_chans`, `_decim` | Число каналов P и коэффициент децимации M: на шаг обрабатываются M входных и P выходных отсчётов. |
| `_x`, `_y` | Входной буфер из M отсчётов и выходной из P отсчётов. |
| `_m`, `_h`, `_as` | Полудлина прототипа, его коэффициенты либо требуемое подавление в dB. |

- [`audio\dsp\firpfbchr_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32042)
- [`audio\dsp\firpfbchr_crcf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32057)
- [`audio\dsp\firpfbchr_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32072) — Удалить `firpfbchr` и освободить внутреннюю память.
- [`audio\dsp\firpfbchr_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32084) — Разделить каналы банком фильтров, записав комплексные базовые отсчёты каждого канала в выходной массив.
- [`audio\dsp\firpfbchr_crcf_get_M`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32097)
- [`audio\dsp\firpfbchr_crcf_get_P`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32109)
- [`audio\dsp\firpfbchr_crcf_get_decim_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32121)
- [`audio\dsp\firpfbchr_crcf_get_m`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32133) — Получить полудлину фильтра-прототипа разделителя каналов.
- [`audio\dsp\firpfbchr_crcf_get_num_channels`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32145)
- [`audio\dsp\firpfbchr_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32157) — Вывести внутренние данные `firpfbchr` в `stdout`.
- [`audio\dsp\firpfbchr_crcf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32169) — Добавить буфер отсчётов в банк фильтров.
- [`audio\dsp\firpfbchr_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32182) — Сбросить внутреннее состояние и буферы `firpfbchr`.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
