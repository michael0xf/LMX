# Фильтры — 1

Фильтры — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

FIR-фильтр хранит коэффициенты и историю входных отсчётов. Расчёт прототипа подготавливает коэффициенты; обработка применяет их к потоку. Банк фильтров содержит несколько фаз или каналов, между которыми выбирает соответствующая операция.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L4636) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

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

- [`audio\dsp\bessel_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L14151)
- [`audio\dsp\bilinear_nd`](../../docs/core_catalog/bindings/audio.lm2#L13011) — Вычислить билинейное z-преобразование через полиномиальные разложения числителя и знаменателя.
- [`audio\dsp\bilinear_zpkf`](../../docs/core_catalog/bindings/audio.lm2#L12944) — Преобразовать аналоговое представление нулей, полюсов и усиления в дискретное билинейным z-преобразованием.
- [`audio\dsp\butter_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L14164) — Вычислить аналоговые нули, полюса и усиление выбранного типа фильтра.
- [`audio\dsp\cheby1_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L13760)
- [`audio\dsp\cheby2_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L13774)
- [`audio\dsp\ellip_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L13703)
- [`audio\dsp\estimate_req_filter_As`](../../docs/core_catalog/bindings/audio.lm2#L5160) — Оценить подавление фильтра в полосе задерживания.
- [`audio\dsp\estimate_req_filter_df`](../../docs/core_catalog/bindings/audio.lm2#L5149) — Оценить ширину переходной полосы фильтра.
- [`audio\dsp\estimate_req_filter_len`](../../docs/core_catalog/bindings/audio.lm2#L4723) — Оценить требуемую длину фильтра.
- [`audio\dsp\fir_group_delay`](../../docs/core_catalog/bindings/audio.lm2#L11431) — Вычислить групповую задержку FIR-фильтра.
- [`audio\dsp\firdespm_copy`](../../docs/core_catalog/bindings/audio.lm2#L16474) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firdespm_create`](../../docs/core_catalog/bindings/audio.lm2#L14620)
- [`audio\dsp\firdespm_create_callback`](../../docs/core_catalog/bindings/audio.lm2#L14636) — Создать объект проектирования FIR-фильтра с пользовательским callback.
- [`audio\dsp\firdespm_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16479)
- [`audio\dsp\firdespm_execute`](../../docs/core_catalog/bindings/audio.lm2#L7852) — Рассчитать фильтр и сохранить коэффициенты в `_h`.
- [`audio\dsp\firdespm_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L13641) — Рассчитать простой фильтр нижних частот.
- [`audio\dsp\firdespm_print`](../../docs/core_catalog/bindings/audio.lm2#L16484) — Вывести внутренние данные проектировщика FIR-фильтра.
- [`audio\dsp\firdespm_run`](../../docs/core_catalog/bindings/audio.lm2#L14603) — Рассчитать фильтр, выполнив полный цикл создания и удаления рабочего объекта.
- [`audio\dsp\iir_group_delay`](../../docs/core_catalog/bindings/audio.lm2#L11772) — Вычислить групповую задержку IIR-фильтра.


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

- [`audio\dsp\firdecim_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L16399) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firdecim_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L14197) — Создать дециматор с внешними коэффициентами.
- [`audio\dsp\firdecim_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L14268) — Создать дециматор по прототипу оконной sinc-функции Kaiser–Bessel.
- [`audio\dsp\firdecim_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L5318) — Создать дециматор по прототипу фильтра.
- [`audio\dsp\firdecim_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16404) — Удалить дециматор и освободить всю внутреннюю память.
- [`audio\dsp\firdecim_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9631) — Выполнить децимацию `_M` входных отсчётов.
- [`audio\dsp\firdecim_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9291) — Выполнить децимацию блока из `_n*_M` входных отсчётов.
- [`audio\dsp\firdecim_cccf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L6876) — Вычислить комплексную частотную характеристику дециматора `H` на частоте `f_c` по коэффициентам фильтра-прототипа.
- [`audio\dsp\firdecim_cccf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L16409) — Получить целочисленный коэффициент децимации.
- [`audio\dsp\firdecim_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L9059) — Получить масштаб выходных данных дециматора.
- [`audio\dsp\firdecim_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L16414) — Вывести свойства дециматора в `stdout`.
- [`audio\dsp\firdecim_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16419) — Сбросить внутреннее состояние дециматора.
- [`audio\dsp\firdecim_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L19708) — Задать масштаб выходных данных дециматора.
- [`audio\dsp\firdecim_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L16424) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firdecim_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L14026) — Создать дециматор с внешними коэффициентами.
- [`audio\dsp\firdecim_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L14273) — Создать дециматор по прототипу оконной sinc-функции Kaiser–Bessel.
- [`audio\dsp\firdecim_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L5323) — Создать дециматор по прототипу фильтра.
- [`audio\dsp\firdecim_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16429) — Удалить дециматор и освободить всю внутреннюю память.
- [`audio\dsp\firdecim_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9636) — Выполнить децимацию `_M` входных отсчётов.
- [`audio\dsp\firdecim_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9296) — Выполнить децимацию блока из `_n*_M` входных отсчётов.
- [`audio\dsp\firdecim_crcf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L6881) — Вычислить комплексную частотную характеристику дециматора `H` на частоте `f_c` по коэффициентам фильтра-прототипа.
- [`audio\dsp\firdecim_crcf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L16434) — Получить целочисленный коэффициент децимации.
- [`audio\dsp\firdecim_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L8018) — Получить масштаб выходных данных дециматора.
- [`audio\dsp\firdecim_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L16439) — Вывести свойства дециматора в `stdout`.
- [`audio\dsp\firdecim_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16444) — Сбросить внутреннее состояние дециматора.
- [`audio\dsp\firdecim_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L6282) — Задать масштаб выходных данных дециматора.
- [`audio\dsp\firdecim_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L16449) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firdecim_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L14031) — Создать дециматор с внешними коэффициентами.
- [`audio\dsp\firdecim_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L14278) — Создать дециматор по прототипу оконной sinc-функции Kaiser–Bessel.
- [`audio\dsp\firdecim_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L5328) — Создать дециматор по прототипу фильтра.
- [`audio\dsp\firdecim_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16454) — Удалить дециматор и освободить всю внутреннюю память.
- [`audio\dsp\firdecim_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L8603) — Выполнить децимацию `_M` входных отсчётов.
- [`audio\dsp\firdecim_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L8690) — Выполнить децимацию блока из `_n*_M` входных отсчётов.
- [`audio\dsp\firdecim_rrrf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L6886) — Вычислить комплексную частотную характеристику дециматора `H` на частоте `f_c` по коэффициентам фильтра-прототипа.
- [`audio\dsp\firdecim_rrrf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L16459) — Получить целочисленный коэффициент децимации.
- [`audio\dsp\firdecim_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L8023) — Получить масштаб выходных данных дециматора.
- [`audio\dsp\firdecim_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L16464) — Вывести свойства дециматора в `stdout`.
- [`audio\dsp\firdecim_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16469) — Сбросить внутреннее состояние дециматора.
- [`audio\dsp\firdecim_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L6287) — Задать масштаб выходных данных дециматора.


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

- [`audio\dsp\firfarrow_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L14390)
- [`audio\dsp\firfarrow_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16489) — Удалить фильтр Farrow и освободить всю внутреннюю память.
- [`audio\dsp\firfarrow_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9199) — Вычислить внутреннее скалярное произведение фильтра Farrow.
- [`audio\dsp\firfarrow_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9301) — Обработать блок отсчётов фильтром Farrow.
- [`audio\dsp\firfarrow_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L6891) — Вычислить комплексную частотную характеристику.
- [`audio\dsp\firfarrow_crcf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L7857) — Получить коэффициенты фильтра Farrow.
- [`audio\dsp\firfarrow_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L16494) — Получить число коэффициентов фильтра Farrow.
- [`audio\dsp\firfarrow_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L5926) — Вычислить групповую задержку в отсчётах.
- [`audio\dsp\firfarrow_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L16499) — Вывести внутренние свойства фильтра Farrow.
- [`audio\dsp\firfarrow_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L19853) — Добавить отсчёт в фильтр Farrow.
- [`audio\dsp\firfarrow_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16504) — Сбросить внутреннее состояние фильтра Farrow.
- [`audio\dsp\firfarrow_crcf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L6131) — Задать дробную задержку фильтра Farrow.
- [`audio\dsp\firfarrow_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L14395)
- [`audio\dsp\firfarrow_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16509) — Удалить фильтр Farrow и освободить всю внутреннюю память.
- [`audio\dsp\firfarrow_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L8177) — Вычислить внутреннее скалярное произведение фильтра Farrow.
- [`audio\dsp\firfarrow_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L8695) — Обработать блок отсчётов фильтром Farrow.
- [`audio\dsp\firfarrow_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L6896) — Вычислить комплексную частотную характеристику.
- [`audio\dsp\firfarrow_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L7862) — Получить коэффициенты фильтра Farrow.
- [`audio\dsp\firfarrow_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L16514) — Получить число коэффициентов фильтра Farrow.
- [`audio\dsp\firfarrow_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L5931) — Вычислить групповую задержку в отсчётах.
- [`audio\dsp\firfarrow_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L16519) — Вывести внутренние свойства фильтра Farrow.
- [`audio\dsp\firfarrow_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L6499) — Добавить отсчёт в фильтр Farrow.
- [`audio\dsp\firfarrow_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16524) — Сбросить внутреннее состояние фильтра Farrow.
- [`audio\dsp\firfarrow_rrrf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L6136) — Задать дробную задержку фильтра Farrow.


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

- [`audio\dsp\firfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L16529) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firfilt_cccf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L9027) — Скопировать внутренние коэффициенты во внешний буфер.
- [`audio\dsp\firfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L12665) — Создать FIR-фильтр, задав массив его коэффициентов.
- [`audio\dsp\firfilt_cccf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L13446) — Создать фильтр подавления постоянной составляющей по прототипу.
- [`audio\dsp\firfilt_cccf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L13511) — Создать фильтр по прототипу алгоритма Parks–McClellan.
- [`audio\dsp\firfilt_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L13603) — Создать фильтр методом оконной sinc-функции Kaiser–Bessel.
- [`audio\dsp\firfilt_cccf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L13533) — Создать режекторный фильтр по прототипу.
- [`audio\dsp\firfilt_cccf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L20691) — Создать прямоугольный фильтр с коэффициентами `h = {1, 1, …, 1}`.
- [`audio\dsp\firfilt_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L5385) — Создать фильтр по корневому прототипу Nyquist.
- [`audio\dsp\firfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16534) — Удалить фильтр и освободить всю внутреннюю память.
- [`audio\dsp\firfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9204) — Вычислить скалярное произведение внутреннего буфера и коэффициентов фильтра.
- [`audio\dsp\firfilt_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9306) — Обработать блок отсчётов; допускается совпадение входного и выходного массивов `_x` и `_y`.
- [`audio\dsp\firfilt_cccf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L7350) — Обработать один отсчёт фильтром; эквивалентно `push()` и `execute()`.
- [`audio\dsp\firfilt_cccf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L6901) — Вычислить комплексную частотную характеристику фильтра.
- [`audio\dsp\firfilt_cccf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L16539) — Получить указатель на массив коэффициентов.
- [`audio\dsp\firfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L16544) — Получить длину фильтра — число внутренних коэффициентов.
- [`audio\dsp\firfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L9064) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\firfilt_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L5936) — Вычислить и вернуть групповую задержку фильтра.
- [`audio\dsp\firfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L16549) — Вывести сведения о фильтре в `stdout`.
- [`audio\dsp\firfilt_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L19858) — Добавить отсчёт во внутренний буфер фильтра.
- [`audio\dsp\firfilt_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L9862) — Пересоздать фильтр с новыми коэффициентами и, при необходимости, другой длиной.
- [`audio\dsp\firfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16554) — Сбросить внутренний буфер фильтра.
- [`audio\dsp\firfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L19713) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\firfilt_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L9931) — Записать блок отсчётов во внутренний буфер фильтра.
- [`audio\dsp\firfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L16559) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firfilt_crcf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L7867) — Скопировать внутренние коэффициенты во внешний буфер.
- [`audio\dsp\firfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L11295) — Создать FIR-фильтр, задав массив его коэффициентов.
- [`audio\dsp\firfilt_crcf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L13451) — Создать фильтр подавления постоянной составляющей по прототипу.
- [`audio\dsp\firfilt_crcf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L13516) — Создать фильтр по прототипу алгоритма Parks–McClellan.
- [`audio\dsp\firfilt_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L13608) — Создать фильтр методом оконной sinc-функции Kaiser–Bessel.
- [`audio\dsp\firfilt_crcf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L13538) — Создать режекторный фильтр по прототипу.
- [`audio\dsp\firfilt_crcf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L20696) — Создать прямоугольный фильтр с коэффициентами `h = {1, 1, …, 1}`.
- [`audio\dsp\firfilt_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L5390) — Создать фильтр по корневому прототипу Nyquist.
- [`audio\dsp\firfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16564) — Удалить фильтр и освободить всю внутреннюю память.
- [`audio\dsp\firfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9209) — Вычислить скалярное произведение внутреннего буфера и коэффициентов фильтра.
- [`audio\dsp\firfilt_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9311) — Обработать блок отсчётов; допускается совпадение входного и выходного массивов `_x` и `_y`.
- [`audio\dsp\firfilt_crcf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L7355) — Обработать один отсчёт фильтром; эквивалентно `push()` и `execute()`.
- [`audio\dsp\firfilt_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L6906) — Вычислить комплексную частотную характеристику фильтра.
- [`audio\dsp\firfilt_crcf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L16569) — Получить указатель на массив коэффициентов.
- [`audio\dsp\firfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L16574) — Получить длину фильтра — число внутренних коэффициентов.
- [`audio\dsp\firfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L8028) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\firfilt_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L5941) — Вычислить и вернуть групповую задержку фильтра.
- [`audio\dsp\firfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L16579) — Вывести сведения о фильтре в `stdout`.
- [`audio\dsp\firfilt_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L19863) — Добавить отсчёт во внутренний буфер фильтра.
- [`audio\dsp\firfilt_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L8854) — Пересоздать фильтр с новыми коэффициентами и, при необходимости, другой длиной.
- [`audio\dsp\firfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16584) — Сбросить внутренний буфер фильтра.
- [`audio\dsp\firfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L6292) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\firfilt_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L9936) — Записать блок отсчётов во внутренний буфер фильтра.
- [`audio\dsp\firfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L16589) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firfilt_rrrf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L7872) — Скопировать внутренние коэффициенты во внешний буфер.
- [`audio\dsp\firfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L11300) — Создать FIR-фильтр, задав массив его коэффициентов.
- [`audio\dsp\firfilt_rrrf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L13456) — Создать фильтр подавления постоянной составляющей по прототипу.
- [`audio\dsp\firfilt_rrrf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L13521) — Создать фильтр по прототипу алгоритма Parks–McClellan.
- [`audio\dsp\firfilt_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L13613) — Создать фильтр методом оконной sinc-функции Kaiser–Bessel.
- [`audio\dsp\firfilt_rrrf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L13543) — Создать режекторный фильтр по прототипу.
- [`audio\dsp\firfilt_rrrf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L20701) — Создать прямоугольный фильтр с коэффициентами `h = {1, 1, …, 1}`.
- [`audio\dsp\firfilt_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L5395) — Создать фильтр по корневому прототипу Nyquist.
- [`audio\dsp\firfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16594) — Удалить фильтр и освободить всю внутреннюю память.
- [`audio\dsp\firfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L8182) — Вычислить скалярное произведение внутреннего буфера и коэффициентов фильтра.
- [`audio\dsp\firfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L8700) — Обработать блок отсчётов; допускается совпадение входного и выходного массивов `_x` и `_y`.
- [`audio\dsp\firfilt_rrrf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L6783) — Обработать один отсчёт фильтром; эквивалентно `push()` и `execute()`.
- [`audio\dsp\firfilt_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L6911) — Вычислить комплексную частотную характеристику фильтра.
- [`audio\dsp\firfilt_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L16599) — Получить указатель на массив коэффициентов.
- [`audio\dsp\firfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L16604) — Получить длину фильтра — число внутренних коэффициентов.
- [`audio\dsp\firfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L8033) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\firfilt_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L5946) — Вычислить и вернуть групповую задержку фильтра.
- [`audio\dsp\firfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L16609) — Вывести сведения о фильтре в `stdout`.
- [`audio\dsp\firfilt_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L6504) — Добавить отсчёт во внутренний буфер фильтра.
- [`audio\dsp\firfilt_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L8859) — Пересоздать фильтр с новыми коэффициентами и, при необходимости, другой длиной.
- [`audio\dsp\firfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16614) — Сбросить внутренний буфер фильтра.
- [`audio\dsp\firfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L6297) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\firfilt_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L8933) — Записать блок отсчётов во внутренний буфер фильтра.


<a id="family-dsp-hilbert"></a>
### Преобразование Hilbert

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Hilbert-decimator: `2×_n` вещественных входных отсчётов → `_n` комплексных. Interpolator: `_n` комплексных → `2×_n` вещественных. |
| `_y0`, `_y1` | Два вещественных выхода `c2r`: сохраняют нижнюю и верхнюю боковые полосы. |
| `_m`, `_as` | Полудлина FIR либо тип IIR-прототипа; подавление/неравномерность задаются в dB. |

- [`audio\dsp\firhilbf_c2r_execute`](../../docs/core_catalog/bindings/audio.lm2#L7487) — Выполнить преобразование Hilbert из комплексного сигнала в вещественный.
- [`audio\dsp\firhilbf_copy`](../../docs/core_catalog/bindings/audio.lm2#L16619) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firhilbf_create`](../../docs/core_catalog/bindings/audio.lm2#L13461) — Создать `firhilb` с заданной полудлиной фильтра и подавлением в полосе задерживания.
- [`audio\dsp\firhilbf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L8291) — Выполнить преобразование Hilbert с децимацией из вещественного сигнала в комплексный.
- [`audio\dsp\firhilbf_decim_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L8809) — Выполнить преобразование Hilbert с децимацией блока вещественных отсчётов в комплексные.
- [`audio\dsp\firhilbf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16624) — Удалить FIR-преобразователь Hilbert и освободить все внутренние объекты и память.
- [`audio\dsp\firhilbf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L7654) — Выполнить интерполяцию Hilbert: из одного комплексного отсчёта получить два вещественных.
- [`audio\dsp\firhilbf_interp_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9438) — Выполнить преобразование Hilbert с интерполяцией блока комплексных отсчётов в вещественные.
- [`audio\dsp\firhilbf_print`](../../docs/core_catalog/bindings/audio.lm2#L16629) — Вывести внутренние данные FIR-преобразователя Hilbert в `stdout`.
- [`audio\dsp\firhilbf_r2c_execute`](../../docs/core_catalog/bindings/audio.lm2#L6955) — Выполнить преобразование Hilbert из вещественного сигнала в комплексный.
- [`audio\dsp\firhilbf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16634) — Сбросить внутреннее состояние FIR-преобразователя Hilbert.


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

- [`audio\dsp\firinterp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L16639) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firinterp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L14209) — Создать интерполятор с внешними коэффициентами.
- [`audio\dsp\firinterp_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L14317) — Создать интерполятор по прототипу оконной sinc-функции Kaiser–Bessel.
- [`audio\dsp\firinterp_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L20530) — Создать линейный интерполятор.
- [`audio\dsp\firinterp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L5342) — Создать интерполятор по прототипу фильтра.
- [`audio\dsp\firinterp_cccf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L20572) — Создать оконный интерполятор.
- [`audio\dsp\firinterp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16644) — Удалить FIR-интерполятор и освободить всю внутреннюю память.
- [`audio\dsp\firinterp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L7360) — По одному входному отсчёту получить `M` выходных, где `M` — коэффициент интерполяции.
- [`audio\dsp\firinterp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9316) — Интерполировать блок входных отсчётов, увеличив частоту в `M` раз.
- [`audio\dsp\firinterp_cccf_flush`](../../docs/core_catalog/bindings/audio.lm2#L9214) — Выполнить интерполяцию с нулевым входом, например для вывода остаточного состояния.
- [`audio\dsp\firinterp_cccf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L16649)
- [`audio\dsp\firinterp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L9069) — Получить масштаб выходных данных интерполятора.
- [`audio\dsp\firinterp_cccf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L16654) — Получить длину каждого подфильтра полифазного банка.
- [`audio\dsp\firinterp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L16659) — Вывести внутренние свойства FIR-интерполятора в `stdout`.
- [`audio\dsp\firinterp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16664)
- [`audio\dsp\firinterp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L19718) — Задать масштаб выходных данных интерполятора.
- [`audio\dsp\firinterp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L16669) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firinterp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L14043) — Создать интерполятор с внешними коэффициентами.
- [`audio\dsp\firinterp_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L14322) — Создать интерполятор по прототипу оконной sinc-функции Kaiser–Bessel.
- [`audio\dsp\firinterp_crcf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L20535) — Создать линейный интерполятор.
- [`audio\dsp\firinterp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L5347) — Создать интерполятор по прототипу фильтра.
- [`audio\dsp\firinterp_crcf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L20577) — Создать оконный интерполятор.
- [`audio\dsp\firinterp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16674) — Удалить FIR-интерполятор и освободить всю внутреннюю память.
- [`audio\dsp\firinterp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L7365) — По одному входному отсчёту получить `M` выходных, где `M` — коэффициент интерполяции.
- [`audio\dsp\firinterp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9321) — Интерполировать блок входных отсчётов, увеличив частоту в `M` раз.
- [`audio\dsp\firinterp_crcf_flush`](../../docs/core_catalog/bindings/audio.lm2#L9219) — Выполнить интерполяцию с нулевым входом, например для вывода остаточного состояния.
- [`audio\dsp\firinterp_crcf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L16679)
- [`audio\dsp\firinterp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L8038) — Получить масштаб выходных данных интерполятора.
- [`audio\dsp\firinterp_crcf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L16684) — Получить длину каждого подфильтра полифазного банка.
- [`audio\dsp\firinterp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L16689) — Вывести внутренние свойства FIR-интерполятора в `stdout`.
- [`audio\dsp\firinterp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16694)
- [`audio\dsp\firinterp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L6302) — Задать масштаб выходных данных интерполятора.
- [`audio\dsp\firinterp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L16699) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firinterp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L14048) — Создать интерполятор с внешними коэффициентами.
- [`audio\dsp\firinterp_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L14327) — Создать интерполятор по прототипу оконной sinc-функции Kaiser–Bessel.
- [`audio\dsp\firinterp_rrrf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L20540) — Создать линейный интерполятор.
- [`audio\dsp\firinterp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L5352) — Создать интерполятор по прототипу фильтра.
- [`audio\dsp\firinterp_rrrf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L20582) — Создать оконный интерполятор.
- [`audio\dsp\firinterp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16704) — Удалить FIR-интерполятор и освободить всю внутреннюю память.
- [`audio\dsp\firinterp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L6788) — По одному входному отсчёту получить `M` выходных, где `M` — коэффициент интерполяции.
- [`audio\dsp\firinterp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L8705) — Интерполировать блок входных отсчётов, увеличив частоту в `M` раз.
- [`audio\dsp\firinterp_rrrf_flush`](../../docs/core_catalog/bindings/audio.lm2#L8187) — Выполнить интерполяцию с нулевым входом, например для вывода остаточного состояния.
- [`audio\dsp\firinterp_rrrf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L16709)
- [`audio\dsp\firinterp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L8043) — Получить масштаб выходных данных интерполятора.
- [`audio\dsp\firinterp_rrrf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L16714) — Получить длину каждого подфильтра полифазного банка.
- [`audio\dsp\firinterp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L16719) — Вывести внутренние свойства FIR-интерполятора в `stdout`.
- [`audio\dsp\firinterp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16724)
- [`audio\dsp\firinterp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L6307) — Задать масштаб выходных данных интерполятора.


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

- [`audio\dsp\firpfb_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L16729) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firpfb_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L14221) — Создать банк из `_num_filters` фильтров, по `_h_len/_num_filters` коэффициентов из внешнего массива в каждом.
- [`audio\dsp\firpfb_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L20846)
- [`audio\dsp\firpfb_cccf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L5539) — Создать банк фильтров по производной корневого прототипа Nyquist.
- [`audio\dsp\firpfb_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L14421)
- [`audio\dsp\firpfb_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L5544) — Создать банк FIR-фильтров по корневому прототипу Nyquist.
- [`audio\dsp\firpfb_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16734) — Удалить банк FIR-фильтров, все его внутренние объекты и память.
- [`audio\dsp\firpfb_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10595) — Вычислить скалярное произведение внутреннего буфера и коэффициентов подфильтра `_i`.
- [`audio\dsp\firpfb_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L10537) — Обработать блок отсчётов подфильтром с индексом `_i`.
- [`audio\dsp\firpfb_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L9074) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\firpfb_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L16739) — Вывести параметры банка FIR-фильтров в `stdout`.
- [`audio\dsp\firpfb_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L19868) — Добавить отсчёт во внутренний буфер фильтра.
- [`audio\dsp\firpfb_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L10672) — Пересоздать банк FIR-фильтров с новыми коэффициентами и, при необходимости, другой длиной.
- [`audio\dsp\firpfb_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16744) — Сбросить внутренний буфер банка FIR-фильтров.
- [`audio\dsp\firpfb_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L19723) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\firpfb_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L9941) — Записать блок отсчётов во внутренний буфер объекта.
- [`audio\dsp\firpfb_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L16749) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firpfb_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L14060) — Создать банк из `_num_filters` фильтров, по `_h_len/_num_filters` коэффициентов из внешнего массива в каждом.
- [`audio\dsp\firpfb_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L20851)
- [`audio\dsp\firpfb_crcf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L5549) — Создать банк фильтров по производной корневого прототипа Nyquist.
- [`audio\dsp\firpfb_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L14426)
- [`audio\dsp\firpfb_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L5554) — Создать банк FIR-фильтров по корневому прототипу Nyquist.
- [`audio\dsp\firpfb_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16754) — Удалить банк FIR-фильтров, все его внутренние объекты и память.
- [`audio\dsp\firpfb_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10600) — Вычислить скалярное произведение внутреннего буфера и коэффициентов подфильтра `_i`.
- [`audio\dsp\firpfb_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L10542) — Обработать блок отсчётов подфильтром с индексом `_i`.
- [`audio\dsp\firpfb_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L8048) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\firpfb_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L16759) — Вывести параметры банка FIR-фильтров в `stdout`.
- [`audio\dsp\firpfb_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L19873) — Добавить отсчёт во внутренний буфер фильтра.
- [`audio\dsp\firpfb_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L10517) — Пересоздать банк FIR-фильтров с новыми коэффициентами и, при необходимости, другой длиной.
- [`audio\dsp\firpfb_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16764) — Сбросить внутренний буфер банка FIR-фильтров.
- [`audio\dsp\firpfb_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L6312) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\firpfb_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L9946) — Записать блок отсчётов во внутренний буфер объекта.
- [`audio\dsp\firpfb_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L16769) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firpfb_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L14065) — Создать банк из `_num_filters` фильтров, по `_h_len/_num_filters` коэффициентов из внешнего массива в каждом.
- [`audio\dsp\firpfb_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L20856)
- [`audio\dsp\firpfb_rrrf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L5559) — Создать банк фильтров по производной корневого прототипа Nyquist.
- [`audio\dsp\firpfb_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L14431)
- [`audio\dsp\firpfb_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L5564) — Создать банк FIR-фильтров по корневому прототипу Nyquist.
- [`audio\dsp\firpfb_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16774) — Удалить банк FIR-фильтров, все его внутренние объекты и память.
- [`audio\dsp\firpfb_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10491) — Вычислить скалярное произведение внутреннего буфера и коэффициентов подфильтра `_i`.
- [`audio\dsp\firpfb_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L10452) — Обработать блок отсчётов подфильтром с индексом `_i`.
- [`audio\dsp\firpfb_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L8053) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\firpfb_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L16779) — Вывести параметры банка FIR-фильтров в `stdout`.
- [`audio\dsp\firpfb_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L6509) — Добавить отсчёт во внутренний буфер фильтра.
- [`audio\dsp\firpfb_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L10522) — Пересоздать банк FIR-фильтров с новыми коэффициентами и, при необходимости, другой длиной.
- [`audio\dsp\firpfb_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16784) — Сбросить внутренний буфер банка FIR-фильтров.
- [`audio\dsp\firpfb_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L6317) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\firpfb_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L8938) — Записать блок отсчётов во внутренний буфер объекта.


<a id="family-dsp-firpfbch"></a>
### Разделение и объединение каналов

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_M`, `_m` | Число каналов и полудлина прототипа фильтра. |
| `_x`, `_y` | Буферы анализа/синтеза каналов. Для `firpfbch` блок содержит M отсчётов; у `firpfbch2` одна сторона содержит M/2, другая M. |
| `_h`, `_p` | `_p` — число коэффициентов на канал; `_h` содержит `_M × _p` коэффициентов прототипа. |
| `_type`, `_ftype`, `_beta`, `_As` | Режим анализа/синтеза, тип прототипа, roll-off и подавление в dB. |

- [`audio\dsp\firpfbch2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L16789) — Рекурсивно скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\firpfbch2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L5473) — Создать `firpfbch2` с внешними коэффициентами фильтра-прототипа.
- [`audio\dsp\firpfbch2_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L5293) — Создать `firpfbch2` по прототипу с окном Kaiser.
- [`audio\dsp\firpfbch2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16794) — Удалить `firpfbch2` и освободить внутреннюю память.
- [`audio\dsp\firpfbch2_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9641)
- [`audio\dsp\firpfbch2_crcf_get_M`](../../docs/core_catalog/bindings/audio.lm2#L16799) — Получить число каналов `M`.
- [`audio\dsp\firpfbch2_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L16804) — Получить полудлину фильтра-прототипа `m`.
- [`audio\dsp\firpfbch2_crcf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L16809) — Получить тип: `LIQUID_ANALYZER` или `LIQUID_SYNTHESIZER`.
- [`audio\dsp\firpfbch2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L16814) — Вывести внутренние данные `firpfbch2`.
- [`audio\dsp\firpfbch2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16819) — Сбросить внутреннее состояние `firpfbch2`.
- [`audio\dsp\firpfbch_cccf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L9646) — Применить банк фильтров к блоку отсчётов в режиме анализа.
- [`audio\dsp\firpfbch_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L5500) — Создать разделитель каналов на полифазном FIR-фильтре с внешними коэффициентами.
- [`audio\dsp\firpfbch_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L5298)
- [`audio\dsp\firpfbch_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L5434)
- [`audio\dsp\firpfbch_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16824)
- [`audio\dsp\firpfbch_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L16829) — Вывести внутренние параметры `firpfbch` в `stdout`.
- [`audio\dsp\firpfbch_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16834) — Сбросить внутреннее состояние `firpfbch`.
- [`audio\dsp\firpfbch_cccf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L9651) — Применить банк фильтров к блоку отсчётов в режиме синтеза.
- [`audio\dsp\firpfbch_crcf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L9656) — Применить банк фильтров к блоку отсчётов в режиме анализа.
- [`audio\dsp\firpfbch_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L5486) — Создать разделитель каналов на полифазном FIR-фильтре с внешними коэффициентами.
- [`audio\dsp\firpfbch_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L5303)
- [`audio\dsp\firpfbch_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L5439)
- [`audio\dsp\firpfbch_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16839)
- [`audio\dsp\firpfbch_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L16844) — Вывести внутренние параметры `firpfbch` в `stdout`.
- [`audio\dsp\firpfbch_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16849) — Сбросить внутреннее состояние `firpfbch`.
- [`audio\dsp\firpfbch_crcf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L9661) — Применить банк фильтров к блоку отсчётов в режиме синтеза.


<a id="family-dsp-firpfbchr"></a>
### Банк каналов с рациональным отношением частот

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_chans`, `_decim` | Число каналов P и коэффициент децимации M: на шаг обрабатываются M входных и P выходных отсчётов. |
| `_x`, `_y` | Входной буфер из M отсчётов и выходной из P отсчётов. |
| `_m`, `_h`, `_as` | Полудлина прототипа, его коэффициенты либо требуемое подавление в dB. |

- [`audio\dsp\firpfbchr_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L14739)
- [`audio\dsp\firpfbchr_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L14687)
- [`audio\dsp\firpfbchr_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16854) — Удалить `firpfbchr` и освободить внутреннюю память.
- [`audio\dsp\firpfbchr_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9224) — Разделить каналы банком фильтров, записав комплексные базовые отсчёты каждого канала в выходной массив.
- [`audio\dsp\firpfbchr_crcf_get_M`](../../docs/core_catalog/bindings/audio.lm2#L16859)
- [`audio\dsp\firpfbchr_crcf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L16864)
- [`audio\dsp\firpfbchr_crcf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L16869)
- [`audio\dsp\firpfbchr_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L16874) — Получить полудлину фильтра-прототипа разделителя каналов.
- [`audio\dsp\firpfbchr_crcf_get_num_channels`](../../docs/core_catalog/bindings/audio.lm2#L16879)
- [`audio\dsp\firpfbchr_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L16884) — Вывести внутренние данные `firpfbchr` в `stdout`.
- [`audio\dsp\firpfbchr_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L9147) — Добавить буфер отсчётов в банк фильтров.
- [`audio\dsp\firpfbchr_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16889) — Сбросить внутреннее состояние и буферы `firpfbchr`.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
