# Осцилляторы и генерация сигналов

Осцилляторы и генерация сигналов — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Осциллятор хранит фазу и частоту и выдаёт следующий отсчёт или блок. NCO также смешивает входной сигнал с собственной фазой; генераторы потоков собирают последовательности символов и несколько источников.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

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

- [`audio\dsp\awgn`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22911)
- [`audio\dsp\cawgn`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23665)
- [`audio\dsp\crandnf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24878)
- [`audio\dsp\randexpf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46592) — Сгенерировать экспоненциальную случайную величину с плотностью `f(x) = λ exp(-λx)`, где `λ > 0`, `x ≥ 0`.
- [`audio\dsp\randexpf_cdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46604)
- [`audio\dsp\randexpf_pdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46617)
- [`audio\dsp\randf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46630) — Сгенерировать равномерное случайное число в `[0,1)`.
- [`audio\dsp\randf_cdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46641)
- [`audio\dsp\randf_pdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46653)
- [`audio\dsp\randgammaf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46665)
- [`audio\dsp\randgammaf_cdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46678)
- [`audio\dsp\randgammaf_pdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46692)
- [`audio\dsp\randnakmf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46706) — Сгенерировать случайную величину Nakagami-m с плотностью `f(x) = 2/Gamma(m) · (m/omega)^m · x^(2m-1) · exp(-(m/omega)x²)`.
- [`audio\dsp\randnakmf_cdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46719)
- [`audio\dsp\randnakmf_pdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46733)
- [`audio\dsp\randnf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46747) — Сгенерировать нормально распределённое случайное число `N(0,1)`.
- [`audio\dsp\randnf_cdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46758)
- [`audio\dsp\randnf_pdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46772)
- [`audio\dsp\randricekf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46786) — Сгенерировать случайную величину Rice-K с параметрами формы `K` и разброса `omega`; `s = sqrt(omega*K/(K+1))`, `sigma = sqrt(0.5*omega/(K+1))`, `x ≥ 0`.
- [`audio\dsp\randricekf_cdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46799)
- [`audio\dsp\randricekf_pdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46813)
- [`audio\dsp\randuf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46827) — Сгенерировать равномерное случайное число в `[a,b)`.
- [`audio\dsp\randuf_cdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46840)
- [`audio\dsp\randuf_pdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46854)
- [`audio\dsp\randweibf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46868) — Сгенерировать величину Weibull с параметрами формы `alpha`, масштаба `beta` и положения `gamma`.
- [`audio\dsp\randweibf_cdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46882)
- [`audio\dsp\randweibf_pdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46897)


<a id="family-dsp-channel"></a>
### Модель канала

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_noise_floor`, `_snr` | Уровень шума и отношение сигнал/шум в dB для модели AWGN-канала. |

- [`audio\dsp\channel_cccf_add_awgn`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24104) — Добавить к каналу белый гауссовский шум.


<a id="family-dsp-dds"></a>
### Синтез и перенос частоты DDS

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_num_stages` | Число каскадов: отношение частот равно `2^_num_stages`. |
| `_fc`, `_bw`, `_as` | Частота/полоса нормированы к частоте дискретизации; подавление `_as`/`_As` и неравномерность `_ap` задаются в dB. |
| `_scale` | Множитель выходных отсчётов: значение для `set_scale`, место для результата `get_scale`. |

- [`audio\dsp\dds_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25063) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\dds_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25075) — Создать цифровой синтезатор.
- [`audio\dsp\dds_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25104) — Удалить цифровой синтезатор.
- [`audio\dsp\dds_cccf_get_num_stages`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25140) — Получить число полуполосных ступеней DDS.
- [`audio\dsp\dds_cccf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25152) — Получить масштаб выходных данных синтезатора.
- [`audio\dsp\dds_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25179) — Вывести внутренние данные синтезатора.
- [`audio\dsp\dds_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25191) — Сбросить внутреннее состояние синтезатора.
- [`audio\dsp\dds_cccf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25203) — Задать масштаб выходных данных синтезатора.


<a id="family-dsp-modem"></a>
### Символьная модуляция

**Аргументы:** `_q` — Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние.

- [`audio\dsp\modem_gen_rand_sym`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41157) — Сгенерировать случайный символ для модуляции.
- [`audio\dsp\modemcf_gen_rand_sym`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41359) — Сгенерировать случайный символ для модуляции.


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

- [`audio\dsp\msourcecf_add_chirp`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41679) — Добавить сигнал с изменяемой частотой и вернуть его идентификатор.
- [`audio\dsp\msourcecf_add_fsk`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41697) — Добавить источник FSK-сигнала и вернуть его идентификатор.
- [`audio\dsp\msourcecf_add_gmsk`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41714) — Добавить источник сигнала GMSK и вернуть его идентификатор.
- [`audio\dsp\msourcecf_add_modem`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41731) — Добавить источник сигнала модема и вернуть его идентификатор.
- [`audio\dsp\msourcecf_add_noise`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41749) — Добавить источник шума и вернуть его идентификатор.
- [`audio\dsp\msourcecf_add_tone`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41764) — Добавить тональный сигнал и вернуть его идентификатор.
- [`audio\dsp\msourcecf_add_user`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41779) — Добавить пользовательский генератор сигнала.
- [`audio\dsp\msourcecf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41796) — Рекурсивно скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\msourcecf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41808) — Создать `msource`, задав параметры разделителя каналов.
- [`audio\dsp\msourcecf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41822) — Создать `msource` с параметрами `M = 1200`, `m = 4`, `as = 60`.
- [`audio\dsp\msourcecf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41833)
- [`audio\dsp\msourcecf_disable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41845) — Отключить источник сигнала по идентификатору.
- [`audio\dsp\msourcecf_enable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41858) — Включить источник сигнала по идентификатору.
- [`audio\dsp\msourcecf_get_frequency`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41871) — Получить смещение несущей сигнала.
- [`audio\dsp\msourcecf_get_gain`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41885) — Получить усиление сигнала в децибелах.
- [`audio\dsp\msourcecf_get_num_samples`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41899) — Получить число отсчётов, уже созданных объектом.
- [`audio\dsp\msourcecf_get_num_samples_source`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41911) — Получить число отсчётов, уже созданных указанным источником.
- [`audio\dsp\msourcecf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41925)
- [`audio\dsp\msourcecf_remove`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41937) — Удалить сигнал по идентификатору; вернуть `0` при успехе.
- [`audio\dsp\msourcecf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41950)
- [`audio\dsp\msourcecf_set_frequency`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41962) — Задать смещение несущей сигнала.
- [`audio\dsp\msourcecf_set_gain`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41976) — Задать усиление сигнала в децибелах.
- [`audio\dsp\msourcecf_write_samples`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41990) — Записать блок отсчётов в выходной буфер.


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

- [`audio\dsp\nco_crcf_adjust_frequency`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42724) — Изменить частоту NCO на заданный шаг в радианах на отсчёт.
- [`audio\dsp\nco_crcf_adjust_phase`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42737) — Изменить фазу NCO на `Δφ` радиан.
- [`audio\dsp\nco_crcf_cexpf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42750) — Вычислить комплексную экспоненту по внутренней фазе.
- [`audio\dsp\nco_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42763) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\nco_crcf_cos`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42775) — Вычислить косинус внутренней фазы.
- [`audio\dsp\nco_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42787) — Создать NCO с фазой в формате с фиксированной или плавающей точкой.
- [`audio\dsp\nco_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42799) — Удалить NCO и освободить всю внутреннюю память.
- [`audio\dsp\nco_crcf_get_frequency`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42811) — Получить частоту NCO в радианах на отсчёт.
- [`audio\dsp\nco_crcf_get_phase`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42823) — Получить фазу NCO в радианах.
- [`audio\dsp\nco_crcf_get_vcodirect_frequency`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42835) — Получить частоту NCO как долю частоты отсчётов `n/m`.
- [`audio\dsp\nco_crcf_mix_block_down`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42849) — Сдвинуть фазу входного вектора вниз на угол NCO, продвигая внутреннюю фазу после каждого отсчёта.
- [`audio\dsp\nco_crcf_mix_block_up`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42864) — Сдвинуть фазу входного вектора вверх на угол NCO, продвигая внутреннюю фазу после каждого отсчёта.
- [`audio\dsp\nco_crcf_mix_down`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42879) — Сдвинуть фазу входного отсчёта вниз на угол NCO.
- [`audio\dsp\nco_crcf_mix_up`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42893) — Сдвинуть фазу входного отсчёта вверх на угол NCO.
- [`audio\dsp\nco_crcf_pll_set_bandwidth`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42907) — Задать ширину полосы внутренней петли фазовой синхронизации.
- [`audio\dsp\nco_crcf_pll_step`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42920) — Скорректировать фазу и частоту внутренней PLL по входной фазовой ошибке и коэффициентам заданной ширины полосы.
- [`audio\dsp\nco_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42933) — Вывести внутренние данные NCO в `stdout`.
- [`audio\dsp\nco_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42945) — Обнулить фазу и частоту, сбросить фильтр петли фазовой синхронизации.
- [`audio\dsp\nco_crcf_set_frequency`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42957) — Задать частоту NCO в радианах на отсчёт.
- [`audio\dsp\nco_crcf_set_phase`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42970) — Задать фазу NCO в радианах.
- [`audio\dsp\nco_crcf_set_vcodirect_frequency`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42983) — Задать частоту NCO как долю частоты отсчётов `n/m`.
- [`audio\dsp\nco_crcf_sin`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42997) — Вычислить синус внутренней фазы.
- [`audio\dsp\nco_crcf_sincos`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43009) — Вычислить синус и косинус внутренней фазы.
- [`audio\dsp\nco_crcf_step`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43023) — Увеличить фазу на внутренний шаг, заданный частотой.


<a id="family-dsp-polynomial"></a>
### Полиномы

| Аргументы | Назначение и использование |
| --- | --- |
| `_p`, `_k` | Коэффициенты полинома и их число; степень равна `_k − 1`. |
| `_roots` | Массив для `_k − 1` комплексных корней. |

- [`audio\dsp\poly_findroots_durandkerner`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44240) — Найти комплексные корни полинома методом Durand–Kerner.
- [`audio\dsp\polyc_findroots_durandkerner`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44444) — Найти комплексные корни полинома методом Durand–Kerner.
- [`audio\dsp\polycf_findroots_durandkerner`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44648) — Найти комплексные корни полинома методом Durand–Kerner.
- [`audio\dsp\polyf_findroots_durandkerner`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44852) — Найти комплексные корни полинома методом Durand–Kerner.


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

- [`audio\dsp\symstreamcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50774) — Рекурсивно скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\symstreamcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50786) — Создать поток символов с параметрами по умолчанию.
- [`audio\dsp\symstreamcf_create_linear`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50797) — Создать поток символов с линейной модуляцией.
- [`audio\dsp\symstreamcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50813) — Удалить поток символов и освободить всю внутреннюю память.
- [`audio\dsp\symstreamcf_get_beta`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50825) — Получить коэффициент избыточной полосы внутреннего фильтра.
- [`audio\dsp\symstreamcf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50837) — Получить задержку в отсчётах.
- [`audio\dsp\symstreamcf_get_ftype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50849) — Получить тип внутреннего фильтра.
- [`audio\dsp\symstreamcf_get_gain`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50861) — Получить внутреннее линейное усиление до интерполяции.
- [`audio\dsp\symstreamcf_get_k`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50873) — Получить внутреннее число отсчётов на символ.
- [`audio\dsp\symstreamcf_get_m`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50885) — Получить полудлину внутреннего фильтра.
- [`audio\dsp\symstreamcf_get_num_samples_total`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50897) — Получить число отсчётов, уже созданных объектом.
- [`audio\dsp\symstreamcf_get_scheme`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50909) — Получить внутреннюю схему линейной модуляции.
- [`audio\dsp\symstreamcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50921) — Вывести параметры потока символов.
- [`audio\dsp\symstreamcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50933) — Сбросить внутреннее состояние потока символов.
- [`audio\dsp\symstreamcf_set_gain`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50945) — Задать внутреннее линейное усиление до интерполяции.
- [`audio\dsp\symstreamcf_set_scheme`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50958) — Задать внутреннюю схему линейной модуляции, сохранив параметры интерполирующего фильтра.
- [`audio\dsp\symstreamcf_write_samples`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50971) — Записать блок отсчётов в выходной буфер.
- [`audio\dsp\symstreamrcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50985) — Рекурсивно скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\symstreamrcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50997) — Создать поток символов с параметрами по умолчанию.
- [`audio\dsp\symstreamrcf_create_linear`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51008) — Создать поток символов с линейной модуляцией.
- [`audio\dsp\symstreamrcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51024) — Удалить поток символов и освободить всю внутреннюю память.
- [`audio\dsp\symstreamrcf_get_beta`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51036) — Получить коэффициент избыточной полосы внутреннего фильтра.
- [`audio\dsp\symstreamrcf_get_bw`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51048) — Получить внутреннюю ширину полосы сигнала — символьную скорость.
- [`audio\dsp\symstreamrcf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51060) — Получить задержку в отсчётах.
- [`audio\dsp\symstreamrcf_get_ftype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51072) — Получить тип внутреннего фильтра.
- [`audio\dsp\symstreamrcf_get_gain`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51084) — Получить внутреннее линейное усиление до интерполяции.
- [`audio\dsp\symstreamrcf_get_m`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51096) — Получить полудлину внутреннего фильтра.
- [`audio\dsp\symstreamrcf_get_scheme`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51108) — Получить внутреннюю схему линейной модуляции.
- [`audio\dsp\symstreamrcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51120) — Вывести параметры потока символов.
- [`audio\dsp\symstreamrcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51132) — Сбросить внутреннее состояние потока символов.
- [`audio\dsp\symstreamrcf_set_gain`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51144) — Задать внутреннее линейное усиление до интерполяции.
- [`audio\dsp\symstreamrcf_set_scheme`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51157) — Задать внутреннюю схему линейной модуляции, сохранив параметры интерполирующего фильтра.
- [`audio\dsp\symstreamrcf_write_samples`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51170) — Записать блок отсчётов в выходной буфер.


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

- [`audio\dsp\synth_crcf_adjust_frequency`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52160)
- [`audio\dsp\synth_crcf_adjust_phase`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52173)
- [`audio\dsp\synth_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52186)
- [`audio\dsp\synth_crcf_despread`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52199)
- [`audio\dsp\synth_crcf_despread_triple`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52213)
- [`audio\dsp\synth_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52229)
- [`audio\dsp\synth_crcf_get_current`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52241)
- [`audio\dsp\synth_crcf_get_frequency`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52253) — Прочитать, задать или скорректировать внутреннюю частоту или фазу.
- [`audio\dsp\synth_crcf_get_half_next`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52265)
- [`audio\dsp\synth_crcf_get_half_previous`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52277)
- [`audio\dsp\synth_crcf_get_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52289)
- [`audio\dsp\synth_crcf_get_phase`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52301)
- [`audio\dsp\synth_crcf_mix_block_down`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52313) — Сдвинуть фазу входного вектора вниз на угол SYNTH с продвижением фазы.
- [`audio\dsp\synth_crcf_mix_block_up`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52328) — Сдвинуть фазу входного вектора вверх на угол SYNTH с продвижением фазы.
- [`audio\dsp\synth_crcf_mix_down`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52343) — Сдвинуть фазу входного отсчёта вниз на угол SYNTH без продвижения фазы синтезатора.
- [`audio\dsp\synth_crcf_mix_up`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52357) — Сдвинуть фазу входного отсчёта вверх на угол SYNTH без продвижения фазы синтезатора.
- [`audio\dsp\synth_crcf_pll_set_bandwidth`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52371)
- [`audio\dsp\synth_crcf_pll_step`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52384)
- [`audio\dsp\synth_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52397)
- [`audio\dsp\synth_crcf_set_frequency`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52409)
- [`audio\dsp\synth_crcf_set_phase`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52422)
- [`audio\dsp\synth_crcf_spread`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52435)
- [`audio\dsp\synth_crcf_step`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52449)


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
