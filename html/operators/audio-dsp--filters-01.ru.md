# Фильтры — 1

Фильтры — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

FIR-фильтр хранит коэффициенты и историю входных отсчётов. Расчёт прототипа подготавливает коэффициенты; обработка применяет их к потоку. Банк фильтров содержит несколько фаз или каналов, между которыми выбирает соответствующая операция.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L5157) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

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

- [`audio\dsp\bessel_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L46162)
- [`audio\dsp\bilinear_nd`](../../docs/core_catalog/bindings/audio.lm2#L46163) — Вычислить билинейное z-преобразование через полиномиальные разложения числителя и знаменателя.
- [`audio\dsp\bilinear_zpkf`](../../docs/core_catalog/bindings/audio.lm2#L46164) — Преобразовать аналоговое представление нулей, полюсов и усиления в дискретное билинейным z-преобразованием.
- [`audio\dsp\butter_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L46217) — Вычислить аналоговые нули, полюса и усиление выбранного типа фильтра.
- [`audio\dsp\cheby1_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L46263)
- [`audio\dsp\cheby2_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L46264)
- [`audio\dsp\ellip_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L46424)
- [`audio\dsp\estimate_req_filter_As`](../../docs/core_catalog/bindings/audio.lm2#L46495) — Оценить подавление фильтра в полосе задерживания.
- [`audio\dsp\estimate_req_filter_df`](../../docs/core_catalog/bindings/audio.lm2#L46496) — Оценить ширину переходной полосы фильтра.
- [`audio\dsp\estimate_req_filter_len`](../../docs/core_catalog/bindings/audio.lm2#L46497) — Оценить требуемую длину фильтра.
- [`audio\dsp\fir_group_delay`](../../docs/core_catalog/bindings/audio.lm2#L46579) — Вычислить групповую задержку FIR-фильтра.
- [`audio\dsp\firdespm_copy`](../../docs/core_catalog/bindings/audio.lm2#L46619) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firdespm_create`](../../docs/core_catalog/bindings/audio.lm2#L46620)
- [`audio\dsp\firdespm_create_callback`](../../docs/core_catalog/bindings/audio.lm2#L46621) — Создать объект проектирования FIR-фильтра с пользовательским callback.
- [`audio\dsp\firdespm_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46622)
- [`audio\dsp\firdespm_execute`](../../docs/core_catalog/bindings/audio.lm2#L46623) — Рассчитать фильтр и сохранить коэффициенты в `_h`.
- [`audio\dsp\firdespm_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L46624) — Рассчитать простой фильтр нижних частот.
- [`audio\dsp\firdespm_print`](../../docs/core_catalog/bindings/audio.lm2#L46625) — Вывести внутренние данные проектировщика FIR-фильтра.
- [`audio\dsp\firdespm_run`](../../docs/core_catalog/bindings/audio.lm2#L46626) — Рассчитать фильтр, выполнив полный цикл создания и удаления рабочего объекта.
- [`audio\dsp\iir_group_delay`](../../docs/core_catalog/bindings/audio.lm2#L47024) — Вычислить групповую задержку IIR-фильтра.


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

- [`audio\dsp\firdecim_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46580) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firdecim_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L46581) — Создать дециматор с внешними коэффициентами.
- [`audio\dsp\firdecim_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46582) — Создать дециматор по прототипу оконной sinc-функции Kaiser–Bessel.
- [`audio\dsp\firdecim_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L46583) — Создать дециматор по прототипу фильтра.
- [`audio\dsp\firdecim_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46584) — Удалить дециматор и освободить всю внутреннюю память.
- [`audio\dsp\firdecim_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46585) — Выполнить децимацию `_M` входных отсчётов.
- [`audio\dsp\firdecim_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46586) — Выполнить децимацию блока из `_n*_M` входных отсчётов.
- [`audio\dsp\firdecim_cccf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L46587) — Вычислить комплексную частотную характеристику дециматора `H` на частоте `f_c` по коэффициентам фильтра-прототипа.
- [`audio\dsp\firdecim_cccf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L46588) — Получить целочисленный коэффициент децимации.
- [`audio\dsp\firdecim_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L46589) — Получить масштаб выходных данных дециматора.
- [`audio\dsp\firdecim_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L46590) — Вывести свойства дециматора в `stdout`.
- [`audio\dsp\firdecim_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46591) — Сбросить внутреннее состояние дециматора.
- [`audio\dsp\firdecim_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L46592) — Задать масштаб выходных данных дециматора.
- [`audio\dsp\firdecim_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46593) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firdecim_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L46594) — Создать дециматор с внешними коэффициентами.
- [`audio\dsp\firdecim_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46595) — Создать дециматор по прототипу оконной sinc-функции Kaiser–Bessel.
- [`audio\dsp\firdecim_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L46596) — Создать дециматор по прототипу фильтра.
- [`audio\dsp\firdecim_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46597) — Удалить дециматор и освободить всю внутреннюю память.
- [`audio\dsp\firdecim_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46598) — Выполнить децимацию `_M` входных отсчётов.
- [`audio\dsp\firdecim_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46599) — Выполнить децимацию блока из `_n*_M` входных отсчётов.
- [`audio\dsp\firdecim_crcf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L46600) — Вычислить комплексную частотную характеристику дециматора `H` на частоте `f_c` по коэффициентам фильтра-прототипа.
- [`audio\dsp\firdecim_crcf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L46601) — Получить целочисленный коэффициент децимации.
- [`audio\dsp\firdecim_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L46602) — Получить масштаб выходных данных дециматора.
- [`audio\dsp\firdecim_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L46603) — Вывести свойства дециматора в `stdout`.
- [`audio\dsp\firdecim_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46604) — Сбросить внутреннее состояние дециматора.
- [`audio\dsp\firdecim_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L46605) — Задать масштаб выходных данных дециматора.
- [`audio\dsp\firdecim_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46606) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firdecim_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L46607) — Создать дециматор с внешними коэффициентами.
- [`audio\dsp\firdecim_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46608) — Создать дециматор по прототипу оконной sinc-функции Kaiser–Bessel.
- [`audio\dsp\firdecim_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L46609) — Создать дециматор по прототипу фильтра.
- [`audio\dsp\firdecim_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46610) — Удалить дециматор и освободить всю внутреннюю память.
- [`audio\dsp\firdecim_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46611) — Выполнить децимацию `_M` входных отсчётов.
- [`audio\dsp\firdecim_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46612) — Выполнить децимацию блока из `_n*_M` входных отсчётов.
- [`audio\dsp\firdecim_rrrf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L46613) — Вычислить комплексную частотную характеристику дециматора `H` на частоте `f_c` по коэффициентам фильтра-прототипа.
- [`audio\dsp\firdecim_rrrf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L46614) — Получить целочисленный коэффициент децимации.
- [`audio\dsp\firdecim_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L46615) — Получить масштаб выходных данных дециматора.
- [`audio\dsp\firdecim_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L46616) — Вывести свойства дециматора в `stdout`.
- [`audio\dsp\firdecim_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46617) — Сбросить внутреннее состояние дециматора.
- [`audio\dsp\firdecim_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L46618) — Задать масштаб выходных данных дециматора.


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

- [`audio\dsp\firfarrow_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L46627)
- [`audio\dsp\firfarrow_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46628) — Удалить фильтр Farrow и освободить всю внутреннюю память.
- [`audio\dsp\firfarrow_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46629) — Вычислить внутреннее скалярное произведение фильтра Farrow.
- [`audio\dsp\firfarrow_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46630) — Обработать блок отсчётов фильтром Farrow.
- [`audio\dsp\firfarrow_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L46631) — Вычислить комплексную частотную характеристику.
- [`audio\dsp\firfarrow_crcf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L46632) — Получить коэффициенты фильтра Farrow.
- [`audio\dsp\firfarrow_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L46633) — Получить число коэффициентов фильтра Farrow.
- [`audio\dsp\firfarrow_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L46634) — Вычислить групповую задержку в отсчётах.
- [`audio\dsp\firfarrow_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L46635) — Вывести внутренние свойства фильтра Farrow.
- [`audio\dsp\firfarrow_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L46636) — Добавить отсчёт в фильтр Farrow.
- [`audio\dsp\firfarrow_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46637) — Сбросить внутреннее состояние фильтра Farrow.
- [`audio\dsp\firfarrow_crcf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L46638) — Задать дробную задержку фильтра Farrow.
- [`audio\dsp\firfarrow_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L46639)
- [`audio\dsp\firfarrow_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46640) — Удалить фильтр Farrow и освободить всю внутреннюю память.
- [`audio\dsp\firfarrow_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46641) — Вычислить внутреннее скалярное произведение фильтра Farrow.
- [`audio\dsp\firfarrow_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46642) — Обработать блок отсчётов фильтром Farrow.
- [`audio\dsp\firfarrow_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L46643) — Вычислить комплексную частотную характеристику.
- [`audio\dsp\firfarrow_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L46644) — Получить коэффициенты фильтра Farrow.
- [`audio\dsp\firfarrow_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L46645) — Получить число коэффициентов фильтра Farrow.
- [`audio\dsp\firfarrow_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L46646) — Вычислить групповую задержку в отсчётах.
- [`audio\dsp\firfarrow_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L46647) — Вывести внутренние свойства фильтра Farrow.
- [`audio\dsp\firfarrow_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L46648) — Добавить отсчёт в фильтр Farrow.
- [`audio\dsp\firfarrow_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46649) — Сбросить внутреннее состояние фильтра Farrow.
- [`audio\dsp\firfarrow_rrrf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L46650) — Задать дробную задержку фильтра Farrow.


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

- [`audio\dsp\firfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46651) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firfilt_cccf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L46652) — Скопировать внутренние коэффициенты во внешний буфер.
- [`audio\dsp\firfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L46653) — Создать FIR-фильтр, задав массив его коэффициентов.
- [`audio\dsp\firfilt_cccf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L46654) — Создать фильтр подавления постоянной составляющей по прототипу.
- [`audio\dsp\firfilt_cccf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L46655) — Создать фильтр по прототипу алгоритма Parks–McClellan.
- [`audio\dsp\firfilt_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46656) — Создать фильтр методом оконной sinc-функции Kaiser–Bessel.
- [`audio\dsp\firfilt_cccf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L46657) — Создать режекторный фильтр по прототипу.
- [`audio\dsp\firfilt_cccf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L46658) — Создать прямоугольный фильтр с коэффициентами `h = {1, 1, …, 1}`.
- [`audio\dsp\firfilt_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L46659) — Создать фильтр по корневому прототипу Nyquist.
- [`audio\dsp\firfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46660) — Удалить фильтр и освободить всю внутреннюю память.
- [`audio\dsp\firfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46661) — Вычислить скалярное произведение внутреннего буфера и коэффициентов фильтра.
- [`audio\dsp\firfilt_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46662) — Обработать блок отсчётов; допускается совпадение входного и выходного массивов `_x` и `_y`.
- [`audio\dsp\firfilt_cccf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L46663) — Обработать один отсчёт фильтром; эквивалентно `push()` и `execute()`.
- [`audio\dsp\firfilt_cccf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L46664) — Вычислить комплексную частотную характеристику фильтра.
- [`audio\dsp\firfilt_cccf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L46665) — Получить указатель на массив коэффициентов.
- [`audio\dsp\firfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L46666) — Получить длину фильтра — число внутренних коэффициентов.
- [`audio\dsp\firfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L46667) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\firfilt_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L46668) — Вычислить и вернуть групповую задержку фильтра.
- [`audio\dsp\firfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L46669) — Вывести сведения о фильтре в `stdout`.
- [`audio\dsp\firfilt_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L46670) — Добавить отсчёт во внутренний буфер фильтра.
- [`audio\dsp\firfilt_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L46671) — Пересоздать фильтр с новыми коэффициентами и, при необходимости, другой длиной.
- [`audio\dsp\firfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46672) — Сбросить внутренний буфер фильтра.
- [`audio\dsp\firfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L46673) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\firfilt_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L46674) — Записать блок отсчётов во внутренний буфер фильтра.
- [`audio\dsp\firfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46675) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firfilt_crcf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L46676) — Скопировать внутренние коэффициенты во внешний буфер.
- [`audio\dsp\firfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L46677) — Создать FIR-фильтр, задав массив его коэффициентов.
- [`audio\dsp\firfilt_crcf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L46678) — Создать фильтр подавления постоянной составляющей по прототипу.
- [`audio\dsp\firfilt_crcf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L46679) — Создать фильтр по прототипу алгоритма Parks–McClellan.
- [`audio\dsp\firfilt_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46680) — Создать фильтр методом оконной sinc-функции Kaiser–Bessel.
- [`audio\dsp\firfilt_crcf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L46681) — Создать режекторный фильтр по прототипу.
- [`audio\dsp\firfilt_crcf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L46682) — Создать прямоугольный фильтр с коэффициентами `h = {1, 1, …, 1}`.
- [`audio\dsp\firfilt_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L46683) — Создать фильтр по корневому прототипу Nyquist.
- [`audio\dsp\firfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46684) — Удалить фильтр и освободить всю внутреннюю память.
- [`audio\dsp\firfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46685) — Вычислить скалярное произведение внутреннего буфера и коэффициентов фильтра.
- [`audio\dsp\firfilt_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46686) — Обработать блок отсчётов; допускается совпадение входного и выходного массивов `_x` и `_y`.
- [`audio\dsp\firfilt_crcf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L46687) — Обработать один отсчёт фильтром; эквивалентно `push()` и `execute()`.
- [`audio\dsp\firfilt_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L46688) — Вычислить комплексную частотную характеристику фильтра.
- [`audio\dsp\firfilt_crcf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L46689) — Получить указатель на массив коэффициентов.
- [`audio\dsp\firfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L46690) — Получить длину фильтра — число внутренних коэффициентов.
- [`audio\dsp\firfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L46691) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\firfilt_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L46692) — Вычислить и вернуть групповую задержку фильтра.
- [`audio\dsp\firfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L46693) — Вывести сведения о фильтре в `stdout`.
- [`audio\dsp\firfilt_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L46694) — Добавить отсчёт во внутренний буфер фильтра.
- [`audio\dsp\firfilt_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L46695) — Пересоздать фильтр с новыми коэффициентами и, при необходимости, другой длиной.
- [`audio\dsp\firfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46696) — Сбросить внутренний буфер фильтра.
- [`audio\dsp\firfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L46697) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\firfilt_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L46698) — Записать блок отсчётов во внутренний буфер фильтра.
- [`audio\dsp\firfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46699) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firfilt_rrrf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L46700) — Скопировать внутренние коэффициенты во внешний буфер.
- [`audio\dsp\firfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L46701) — Создать FIR-фильтр, задав массив его коэффициентов.
- [`audio\dsp\firfilt_rrrf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L46702) — Создать фильтр подавления постоянной составляющей по прототипу.
- [`audio\dsp\firfilt_rrrf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L46703) — Создать фильтр по прототипу алгоритма Parks–McClellan.
- [`audio\dsp\firfilt_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46704) — Создать фильтр методом оконной sinc-функции Kaiser–Bessel.
- [`audio\dsp\firfilt_rrrf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L46705) — Создать режекторный фильтр по прототипу.
- [`audio\dsp\firfilt_rrrf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L46706) — Создать прямоугольный фильтр с коэффициентами `h = {1, 1, …, 1}`.
- [`audio\dsp\firfilt_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L46707) — Создать фильтр по корневому прототипу Nyquist.
- [`audio\dsp\firfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46708) — Удалить фильтр и освободить всю внутреннюю память.
- [`audio\dsp\firfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46709) — Вычислить скалярное произведение внутреннего буфера и коэффициентов фильтра.
- [`audio\dsp\firfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46710) — Обработать блок отсчётов; допускается совпадение входного и выходного массивов `_x` и `_y`.
- [`audio\dsp\firfilt_rrrf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L46711) — Обработать один отсчёт фильтром; эквивалентно `push()` и `execute()`.
- [`audio\dsp\firfilt_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L46712) — Вычислить комплексную частотную характеристику фильтра.
- [`audio\dsp\firfilt_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L46713) — Получить указатель на массив коэффициентов.
- [`audio\dsp\firfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L46714) — Получить длину фильтра — число внутренних коэффициентов.
- [`audio\dsp\firfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L46715) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\firfilt_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L46716) — Вычислить и вернуть групповую задержку фильтра.
- [`audio\dsp\firfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L46717) — Вывести сведения о фильтре в `stdout`.
- [`audio\dsp\firfilt_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L46718) — Добавить отсчёт во внутренний буфер фильтра.
- [`audio\dsp\firfilt_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L46719) — Пересоздать фильтр с новыми коэффициентами и, при необходимости, другой длиной.
- [`audio\dsp\firfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46720) — Сбросить внутренний буфер фильтра.
- [`audio\dsp\firfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L46721) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\firfilt_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L46722) — Записать блок отсчётов во внутренний буфер фильтра.


<a id="family-dsp-hilbert"></a>
### Преобразование Hilbert

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Hilbert-decimator: `2×_n` вещественных входных отсчётов → `_n` комплексных. Interpolator: `_n` комплексных → `2×_n` вещественных. |
| `_y0`, `_y1` | Два вещественных выхода `c2r`: сохраняют нижнюю и верхнюю боковые полосы. |
| `_m`, `_as` | Полудлина FIR либо тип IIR-прототипа; подавление/неравномерность задаются в dB. |

- [`audio\dsp\firhilbf_c2r_execute`](../../docs/core_catalog/bindings/audio.lm2#L46723) — Выполнить преобразование Hilbert из комплексного сигнала в вещественный.
- [`audio\dsp\firhilbf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46724) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firhilbf_create`](../../docs/core_catalog/bindings/audio.lm2#L46725) — Создать `firhilb` с заданной полудлиной фильтра и подавлением в полосе задерживания.
- [`audio\dsp\firhilbf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L46726) — Выполнить преобразование Hilbert с децимацией из вещественного сигнала в комплексный.
- [`audio\dsp\firhilbf_decim_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46727) — Выполнить преобразование Hilbert с децимацией блока вещественных отсчётов в комплексные.
- [`audio\dsp\firhilbf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46728) — Удалить FIR-преобразователь Hilbert и освободить все внутренние объекты и память.
- [`audio\dsp\firhilbf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L46729) — Выполнить интерполяцию Hilbert: из одного комплексного отсчёта получить два вещественных.
- [`audio\dsp\firhilbf_interp_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46730) — Выполнить преобразование Hilbert с интерполяцией блока комплексных отсчётов в вещественные.
- [`audio\dsp\firhilbf_print`](../../docs/core_catalog/bindings/audio.lm2#L46731) — Вывести внутренние данные FIR-преобразователя Hilbert в `stdout`.
- [`audio\dsp\firhilbf_r2c_execute`](../../docs/core_catalog/bindings/audio.lm2#L46732) — Выполнить преобразование Hilbert из вещественного сигнала в комплексный.
- [`audio\dsp\firhilbf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46733) — Сбросить внутреннее состояние FIR-преобразователя Hilbert.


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

- [`audio\dsp\firinterp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46734) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firinterp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L46735) — Создать интерполятор с внешними коэффициентами.
- [`audio\dsp\firinterp_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46736) — Создать интерполятор по прототипу оконной sinc-функции Kaiser–Bessel.
- [`audio\dsp\firinterp_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L46737) — Создать линейный интерполятор.
- [`audio\dsp\firinterp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L46738) — Создать интерполятор по прототипу фильтра.
- [`audio\dsp\firinterp_cccf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L46739) — Создать оконный интерполятор.
- [`audio\dsp\firinterp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46740) — Удалить FIR-интерполятор и освободить всю внутреннюю память.
- [`audio\dsp\firinterp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46741) — По одному входному отсчёту получить `M` выходных, где `M` — коэффициент интерполяции.
- [`audio\dsp\firinterp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46742) — Интерполировать блок входных отсчётов, увеличив частоту в `M` раз.
- [`audio\dsp\firinterp_cccf_flush`](../../docs/core_catalog/bindings/audio.lm2#L46743) — Выполнить интерполяцию с нулевым входом, например для вывода остаточного состояния.
- [`audio\dsp\firinterp_cccf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L46744)
- [`audio\dsp\firinterp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L46745) — Получить масштаб выходных данных интерполятора.
- [`audio\dsp\firinterp_cccf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L46746) — Получить длину каждого подфильтра полифазного банка.
- [`audio\dsp\firinterp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L46747) — Вывести внутренние свойства FIR-интерполятора в `stdout`.
- [`audio\dsp\firinterp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46748)
- [`audio\dsp\firinterp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L46749) — Задать масштаб выходных данных интерполятора.
- [`audio\dsp\firinterp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46750) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firinterp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L46751) — Создать интерполятор с внешними коэффициентами.
- [`audio\dsp\firinterp_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46752) — Создать интерполятор по прототипу оконной sinc-функции Kaiser–Bessel.
- [`audio\dsp\firinterp_crcf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L46753) — Создать линейный интерполятор.
- [`audio\dsp\firinterp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L46754) — Создать интерполятор по прототипу фильтра.
- [`audio\dsp\firinterp_crcf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L46755) — Создать оконный интерполятор.
- [`audio\dsp\firinterp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46756) — Удалить FIR-интерполятор и освободить всю внутреннюю память.
- [`audio\dsp\firinterp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46757) — По одному входному отсчёту получить `M` выходных, где `M` — коэффициент интерполяции.
- [`audio\dsp\firinterp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46758) — Интерполировать блок входных отсчётов, увеличив частоту в `M` раз.
- [`audio\dsp\firinterp_crcf_flush`](../../docs/core_catalog/bindings/audio.lm2#L46759) — Выполнить интерполяцию с нулевым входом, например для вывода остаточного состояния.
- [`audio\dsp\firinterp_crcf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L46760)
- [`audio\dsp\firinterp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L46761) — Получить масштаб выходных данных интерполятора.
- [`audio\dsp\firinterp_crcf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L46762) — Получить длину каждого подфильтра полифазного банка.
- [`audio\dsp\firinterp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L46763) — Вывести внутренние свойства FIR-интерполятора в `stdout`.
- [`audio\dsp\firinterp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46764)
- [`audio\dsp\firinterp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L46765) — Задать масштаб выходных данных интерполятора.
- [`audio\dsp\firinterp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46766) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firinterp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L46767) — Создать интерполятор с внешними коэффициентами.
- [`audio\dsp\firinterp_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46768) — Создать интерполятор по прототипу оконной sinc-функции Kaiser–Bessel.
- [`audio\dsp\firinterp_rrrf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L46769) — Создать линейный интерполятор.
- [`audio\dsp\firinterp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L46770) — Создать интерполятор по прототипу фильтра.
- [`audio\dsp\firinterp_rrrf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L46771) — Создать оконный интерполятор.
- [`audio\dsp\firinterp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46772) — Удалить FIR-интерполятор и освободить всю внутреннюю память.
- [`audio\dsp\firinterp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46773) — По одному входному отсчёту получить `M` выходных, где `M` — коэффициент интерполяции.
- [`audio\dsp\firinterp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46774) — Интерполировать блок входных отсчётов, увеличив частоту в `M` раз.
- [`audio\dsp\firinterp_rrrf_flush`](../../docs/core_catalog/bindings/audio.lm2#L46775) — Выполнить интерполяцию с нулевым входом, например для вывода остаточного состояния.
- [`audio\dsp\firinterp_rrrf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L46776)
- [`audio\dsp\firinterp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L46777) — Получить масштаб выходных данных интерполятора.
- [`audio\dsp\firinterp_rrrf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L46778) — Получить длину каждого подфильтра полифазного банка.
- [`audio\dsp\firinterp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L46779) — Вывести внутренние свойства FIR-интерполятора в `stdout`.
- [`audio\dsp\firinterp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46780)
- [`audio\dsp\firinterp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L46781) — Задать масштаб выходных данных интерполятора.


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

- [`audio\dsp\firpfb_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46782) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firpfb_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L46783) — Создать банк из `_num_filters` фильтров, по `_h_len/_num_filters` коэффициентов из внешнего массива в каждом.
- [`audio\dsp\firpfb_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L46784)
- [`audio\dsp\firpfb_cccf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L46785) — Создать банк фильтров по производной корневого прототипа Nyquist.
- [`audio\dsp\firpfb_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46786)
- [`audio\dsp\firpfb_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L46787) — Создать банк FIR-фильтров по корневому прототипу Nyquist.
- [`audio\dsp\firpfb_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46788) — Удалить банк FIR-фильтров, все его внутренние объекты и память.
- [`audio\dsp\firpfb_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46789) — Вычислить скалярное произведение внутреннего буфера и коэффициентов подфильтра `_i`.
- [`audio\dsp\firpfb_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46790) — Обработать блок отсчётов подфильтром с индексом `_i`.
- [`audio\dsp\firpfb_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L46791) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\firpfb_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L46792) — Вывести параметры банка FIR-фильтров в `stdout`.
- [`audio\dsp\firpfb_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L46793) — Добавить отсчёт во внутренний буфер фильтра.
- [`audio\dsp\firpfb_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L46794) — Пересоздать банк FIR-фильтров с новыми коэффициентами и, при необходимости, другой длиной.
- [`audio\dsp\firpfb_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46795) — Сбросить внутренний буфер банка FIR-фильтров.
- [`audio\dsp\firpfb_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L46796) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\firpfb_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L46797) — Записать блок отсчётов во внутренний буфер объекта.
- [`audio\dsp\firpfb_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46798) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firpfb_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L46799) — Создать банк из `_num_filters` фильтров, по `_h_len/_num_filters` коэффициентов из внешнего массива в каждом.
- [`audio\dsp\firpfb_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L46800)
- [`audio\dsp\firpfb_crcf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L46801) — Создать банк фильтров по производной корневого прототипа Nyquist.
- [`audio\dsp\firpfb_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46802)
- [`audio\dsp\firpfb_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L46803) — Создать банк FIR-фильтров по корневому прототипу Nyquist.
- [`audio\dsp\firpfb_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46804) — Удалить банк FIR-фильтров, все его внутренние объекты и память.
- [`audio\dsp\firpfb_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46805) — Вычислить скалярное произведение внутреннего буфера и коэффициентов подфильтра `_i`.
- [`audio\dsp\firpfb_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46806) — Обработать блок отсчётов подфильтром с индексом `_i`.
- [`audio\dsp\firpfb_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L46807) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\firpfb_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L46808) — Вывести параметры банка FIR-фильтров в `stdout`.
- [`audio\dsp\firpfb_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L46809) — Добавить отсчёт во внутренний буфер фильтра.
- [`audio\dsp\firpfb_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L46810) — Пересоздать банк FIR-фильтров с новыми коэффициентами и, при необходимости, другой длиной.
- [`audio\dsp\firpfb_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46811) — Сбросить внутренний буфер банка FIR-фильтров.
- [`audio\dsp\firpfb_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L46812) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\firpfb_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L46813) — Записать блок отсчётов во внутренний буфер объекта.
- [`audio\dsp\firpfb_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46814) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firpfb_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L46815) — Создать банк из `_num_filters` фильтров, по `_h_len/_num_filters` коэффициентов из внешнего массива в каждом.
- [`audio\dsp\firpfb_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L46816)
- [`audio\dsp\firpfb_rrrf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L46817) — Создать банк фильтров по производной корневого прототипа Nyquist.
- [`audio\dsp\firpfb_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46818)
- [`audio\dsp\firpfb_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L46819) — Создать банк FIR-фильтров по корневому прототипу Nyquist.
- [`audio\dsp\firpfb_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46820) — Удалить банк FIR-фильтров, все его внутренние объекты и память.
- [`audio\dsp\firpfb_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46821) — Вычислить скалярное произведение внутреннего буфера и коэффициентов подфильтра `_i`.
- [`audio\dsp\firpfb_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46822) — Обработать блок отсчётов подфильтром с индексом `_i`.
- [`audio\dsp\firpfb_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L46823) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\firpfb_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L46824) — Вывести параметры банка FIR-фильтров в `stdout`.
- [`audio\dsp\firpfb_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L46825) — Добавить отсчёт во внутренний буфер фильтра.
- [`audio\dsp\firpfb_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L46826) — Пересоздать банк FIR-фильтров с новыми коэффициентами и, при необходимости, другой длиной.
- [`audio\dsp\firpfb_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46827) — Сбросить внутренний буфер банка FIR-фильтров.
- [`audio\dsp\firpfb_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L46828) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\firpfb_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L46829) — Записать блок отсчётов во внутренний буфер объекта.


<a id="family-dsp-firpfbch"></a>
### Разделение и объединение каналов

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_M`, `_m` | Число каналов и полудлина прототипа фильтра. |
| `_x`, `_y` | Буферы анализа/синтеза каналов. Для `firpfbch` блок содержит M отсчётов; у `firpfbch2` одна сторона содержит M/2, другая M. |
| `_h`, `_p` | `_p` — число коэффициентов на канал; `_h` содержит `_M × _p` коэффициентов прототипа. |
| `_type`, `_ftype`, `_beta`, `_As` | Режим анализа/синтеза, тип прототипа, roll-off и подавление в dB. |

- [`audio\dsp\firpfbch2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46830) — Рекурсивно скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firpfbch2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L46831) — Создать `firpfbch2` с внешними коэффициентами фильтра-прототипа.
- [`audio\dsp\firpfbch2_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46832) — Создать `firpfbch2` по прототипу с окном Kaiser.
- [`audio\dsp\firpfbch2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46833) — Удалить `firpfbch2` и освободить внутреннюю память.
- [`audio\dsp\firpfbch2_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46834)
- [`audio\dsp\firpfbch2_crcf_get_M`](../../docs/core_catalog/bindings/audio.lm2#L46835) — Получить число каналов `M`.
- [`audio\dsp\firpfbch2_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L46836) — Получить полудлину фильтра-прототипа `m`.
- [`audio\dsp\firpfbch2_crcf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L46837) — Получить тип: `LIQUID_ANALYZER` или `LIQUID_SYNTHESIZER`.
- [`audio\dsp\firpfbch2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L46838) — Вывести внутренние данные `firpfbch2`.
- [`audio\dsp\firpfbch2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46839) — Сбросить внутреннее состояние `firpfbch2`.
- [`audio\dsp\firpfbch_cccf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L46840) — Применить банк фильтров к блоку отсчётов в режиме анализа.
- [`audio\dsp\firpfbch_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L46841) — Создать разделитель каналов на полифазном FIR-фильтре с внешними коэффициентами.
- [`audio\dsp\firpfbch_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46842)
- [`audio\dsp\firpfbch_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L46843)
- [`audio\dsp\firpfbch_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46844)
- [`audio\dsp\firpfbch_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L46845) — Вывести внутренние параметры `firpfbch` в `stdout`.
- [`audio\dsp\firpfbch_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46846) — Сбросить внутреннее состояние `firpfbch`.
- [`audio\dsp\firpfbch_cccf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L46847) — Применить банк фильтров к блоку отсчётов в режиме синтеза.
- [`audio\dsp\firpfbch_crcf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L46848) — Применить банк фильтров к блоку отсчётов в режиме анализа.
- [`audio\dsp\firpfbch_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L46849) — Создать разделитель каналов на полифазном FIR-фильтре с внешними коэффициентами.
- [`audio\dsp\firpfbch_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46850)
- [`audio\dsp\firpfbch_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L46851)
- [`audio\dsp\firpfbch_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46852)
- [`audio\dsp\firpfbch_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L46853) — Вывести внутренние параметры `firpfbch` в `stdout`.
- [`audio\dsp\firpfbch_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46854) — Сбросить внутреннее состояние `firpfbch`.
- [`audio\dsp\firpfbch_crcf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L46855) — Применить банк фильтров к блоку отсчётов в режиме синтеза.


<a id="family-dsp-firpfbchr"></a>
### Банк каналов с рациональным отношением частот

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_chans`, `_decim` | Число каналов P и коэффициент децимации M: на шаг обрабатываются M входных и P выходных отсчётов. |
| `_x`, `_y` | Входной буфер из M отсчётов и выходной из P отсчётов. |
| `_m`, `_h`, `_as` | Полудлина прототипа, его коэффициенты либо требуемое подавление в dB. |

- [`audio\dsp\firpfbchr_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L46856)
- [`audio\dsp\firpfbchr_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46857)
- [`audio\dsp\firpfbchr_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46858) — Удалить `firpfbchr` и освободить внутреннюю память.
- [`audio\dsp\firpfbchr_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46859) — Разделить каналы банком фильтров, записав комплексные базовые отсчёты каждого канала в выходной массив.
- [`audio\dsp\firpfbchr_crcf_get_M`](../../docs/core_catalog/bindings/audio.lm2#L46860)
- [`audio\dsp\firpfbchr_crcf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L46861)
- [`audio\dsp\firpfbchr_crcf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L46862)
- [`audio\dsp\firpfbchr_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L46863) — Получить полудлину фильтра-прототипа разделителя каналов.
- [`audio\dsp\firpfbchr_crcf_get_num_channels`](../../docs/core_catalog/bindings/audio.lm2#L46864)
- [`audio\dsp\firpfbchr_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L46865) — Вывести внутренние данные `firpfbchr` в `stdout`.
- [`audio\dsp\firpfbchr_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L46866) — Добавить буфер отсчётов в банк фильтров.
- [`audio\dsp\firpfbchr_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46867) — Сбросить внутреннее состояние и буферы `firpfbchr`.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
