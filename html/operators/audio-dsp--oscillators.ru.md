# Осцилляторы и генерация сигналов

Осцилляторы и генерация сигналов — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Осциллятор хранит фазу и частоту и выдаёт следующий отсчёт или блок. NCO также смешивает входной сигнал с собственной фазой; генераторы потоков собирают последовательности символов и несколько источников.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L4636) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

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

- [`audio\dsp\awgn`](../../docs/core_catalog/bindings/audio.lm2#L10897)
- [`audio\dsp\cawgn`](../../docs/core_catalog/bindings/audio.lm2#L12377)
- [`audio\dsp\crandnf`](../../docs/core_catalog/bindings/audio.lm2#L20241)
- [`audio\dsp\randexpf`](../../docs/core_catalog/bindings/audio.lm2#L4748) — Сгенерировать экспоненциальную случайную величину с плотностью `f(x) = λ exp(-λx)`, где `λ > 0`, `x ≥ 0`.
- [`audio\dsp\randexpf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L4960)
- [`audio\dsp\randexpf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L4965)
- [`audio\dsp\randf`](../../docs/core_catalog/bindings/audio.lm2#L14942) — Сгенерировать равномерное случайное число в `[0,1)`.
- [`audio\dsp\randf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L4853)
- [`audio\dsp\randf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L4858)
- [`audio\dsp\randgammaf`](../../docs/core_catalog/bindings/audio.lm2#L4690)
- [`audio\dsp\randgammaf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L4927)
- [`audio\dsp\randgammaf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L4932)
- [`audio\dsp\randnakmf`](../../docs/core_catalog/bindings/audio.lm2#L4759) — Сгенерировать случайную величину Nakagami-m с плотностью `f(x) = 2/Gamma(m) · (m/omega)^m · x^(2m-1) · exp(-(m/omega)x²)`.
- [`audio\dsp\randnakmf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L4977)
- [`audio\dsp\randnakmf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L4982)
- [`audio\dsp\randnf`](../../docs/core_catalog/bindings/audio.lm2#L14947) — Сгенерировать нормально распределённое случайное число `N(0,1)`.
- [`audio\dsp\randnf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L4944)
- [`audio\dsp\randnf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L4949)
- [`audio\dsp\randricekf`](../../docs/core_catalog/bindings/audio.lm2#L4643) — Сгенерировать случайную величину Rice-K с параметрами формы `K` и разброса `omega`; `s = sqrt(omega*K/(K+1))`, `sigma = sqrt(0.5*omega/(K+1))`, `x ≥ 0`.
- [`audio\dsp\randricekf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L4875)
- [`audio\dsp\randricekf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L4880)
- [`audio\dsp\randuf`](../../docs/core_catalog/bindings/audio.lm2#L4654) — Сгенерировать равномерное случайное число в `[a,b)`.
- [`audio\dsp\randuf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L4892)
- [`audio\dsp\randuf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L4897)
- [`audio\dsp\randweibf`](../../docs/core_catalog/bindings/audio.lm2#L4702) — Сгенерировать величину Weibull с параметрами формы `alpha`, масштаба `beta` и положения `gamma`.
- [`audio\dsp\randweibf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L4910)
- [`audio\dsp\randweibf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L4915)


<a id="family-dsp-channel"></a>
### Модель канала

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_noise_floor`, `_snr` | Уровень шума и отношение сигнал/шум в dB для модели AWGN-канала. |

- [`audio\dsp\channel_cccf_add_awgn`](../../docs/core_catalog/bindings/audio.lm2#L6594) — Добавить к каналу белый гауссовский шум.


<a id="family-dsp-dds"></a>
### Синтез и перенос частоты DDS

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_num_stages` | Число каскадов: отношение частот равно `2^_num_stages`. |
| `_fc`, `_bw`, `_as` | Частота/полоса нормированы к частоте дискретизации; подавление `_as`/`_As` и неравномерность `_ap` задаются в dB. |
| `_scale` | Множитель выходных отсчётов: значение для `set_scale`, место для результата `get_scale`. |

- [`audio\dsp\dds_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L15909) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\dds_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L13626) — Создать цифровой синтезатор.
- [`audio\dsp\dds_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15914) — Удалить цифровой синтезатор.
- [`audio\dsp\dds_cccf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L15929) — Получить число полуполосных ступеней DDS.
- [`audio\dsp\dds_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L9049) — Получить масштаб выходных данных синтезатора.
- [`audio\dsp\dds_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L15934) — Вывести внутренние данные синтезатора.
- [`audio\dsp\dds_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L15939) — Сбросить внутреннее состояние синтезатора.
- [`audio\dsp\dds_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L19698) — Задать масштаб выходных данных синтезатора.


<a id="family-dsp-modem"></a>
### Символьная модуляция

**Аргументы:** `_q` — Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние.

- [`audio\dsp\modem_gen_rand_sym`](../../docs/core_catalog/bindings/audio.lm2#L17629) — Сгенерировать случайный символ для модуляции.
- [`audio\dsp\modemcf_gen_rand_sym`](../../docs/core_catalog/bindings/audio.lm2#L17674) — Сгенерировать случайный символ для модуляции.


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

- [`audio\dsp\msourcecf_add_chirp`](../../docs/core_catalog/bindings/audio.lm2#L6683) — Добавить сигнал с изменяемой частотой и вернуть его идентификатор.
- [`audio\dsp\msourcecf_add_fsk`](../../docs/core_catalog/bindings/audio.lm2#L6748) — Добавить источник FSK-сигнала и вернуть его идентификатор.
- [`audio\dsp\msourcecf_add_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L6732) — Добавить источник сигнала GMSK и вернуть его идентификатор.
- [`audio\dsp\msourcecf_add_modem`](../../docs/core_catalog/bindings/audio.lm2#L6700) — Добавить источник сигнала модема и вернуть его идентификатор.
- [`audio\dsp\msourcecf_add_noise`](../../docs/core_catalog/bindings/audio.lm2#L6661) — Добавить источник шума и вернуть его идентификатор.
- [`audio\dsp\msourcecf_add_tone`](../../docs/core_catalog/bindings/audio.lm2#L6666) — Добавить тональный сигнал и вернуть его идентификатор.
- [`audio\dsp\msourcecf_add_user`](../../docs/core_catalog/bindings/audio.lm2#L6716) — Добавить пользовательский генератор сигнала.
- [`audio\dsp\msourcecf_copy`](../../docs/core_catalog/bindings/audio.lm2#L17709) — Рекурсивно скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\msourcecf_create`](../../docs/core_catalog/bindings/audio.lm2#L14283) — Создать `msource`, задав параметры разделителя каналов.
- [`audio\dsp\msourcecf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L14932) — Создать `msource` с параметрами `M = 1200`, `m = 4`, `as = 60`.
- [`audio\dsp\msourcecf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17714)
- [`audio\dsp\msourcecf_disable`](../../docs/core_catalog/bindings/audio.lm2#L7014) — Отключить источник сигнала по идентификатору.
- [`audio\dsp\msourcecf_enable`](../../docs/core_catalog/bindings/audio.lm2#L7019) — Включить источник сигнала по идентификатору.
- [`audio\dsp\msourcecf_get_frequency`](../../docs/core_catalog/bindings/audio.lm2#L7157) — Получить смещение несущей сигнала.
- [`audio\dsp\msourcecf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L7169) — Получить усиление сигнала в децибелах.
- [`audio\dsp\msourcecf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L17719) — Получить число отсчётов, уже созданных объектом.
- [`audio\dsp\msourcecf_get_num_samples_source`](../../docs/core_catalog/bindings/audio.lm2#L7181) — Получить число отсчётов, уже созданных указанным источником.
- [`audio\dsp\msourcecf_print`](../../docs/core_catalog/bindings/audio.lm2#L17724)
- [`audio\dsp\msourcecf_remove`](../../docs/core_catalog/bindings/audio.lm2#L7024) — Удалить сигнал по идентификатору; вернуть `0` при успехе.
- [`audio\dsp\msourcecf_reset`](../../docs/core_catalog/bindings/audio.lm2#L17729)
- [`audio\dsp\msourcecf_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L7132) — Задать смещение несущей сигнала.
- [`audio\dsp\msourcecf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L7144) — Задать усиление сигнала в децибелах.
- [`audio\dsp\msourcecf_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L9791) — Записать блок отсчётов в выходной буфер.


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

- [`audio\dsp\nco_crcf_adjust_frequency`](../../docs/core_catalog/bindings/audio.lm2#L6368) — Изменить частоту NCO на заданный шаг в радианах на отсчёт.
- [`audio\dsp\nco_crcf_adjust_phase`](../../docs/core_catalog/bindings/audio.lm2#L5847) — Изменить фазу NCO на `Δφ` радиан.
- [`audio\dsp\nco_crcf_cexpf`](../../docs/core_catalog/bindings/audio.lm2#L9229) — Вычислить комплексную экспоненту по внутренней фазе.
- [`audio\dsp\nco_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L17944) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\nco_crcf_cos`](../../docs/core_catalog/bindings/audio.lm2#L17949) — Вычислить косинус внутренней фазы.
- [`audio\dsp\nco_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L19958) — Создать NCO с фазой в формате с фиксированной или плавающей точкой.
- [`audio\dsp\nco_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17954) — Удалить NCO и освободить всю внутреннюю память.
- [`audio\dsp\nco_crcf_get_frequency`](../../docs/core_catalog/bindings/audio.lm2#L17959) — Получить частоту NCO в радианах на отсчёт.
- [`audio\dsp\nco_crcf_get_phase`](../../docs/core_catalog/bindings/audio.lm2#L17964) — Получить фазу NCO в радианах.
- [`audio\dsp\nco_crcf_get_vcodirect_frequency`](../../docs/core_catalog/bindings/audio.lm2#L8545) — Получить частоту NCO как долю частоты отсчётов `n/m`.
- [`audio\dsp\nco_crcf_mix_block_down`](../../docs/core_catalog/bindings/audio.lm2#L9495) — Сдвинуть фазу входного вектора вниз на угол NCO, продвигая внутреннюю фазу после каждого отсчёта.
- [`audio\dsp\nco_crcf_mix_block_up`](../../docs/core_catalog/bindings/audio.lm2#L9500) — Сдвинуть фазу входного вектора вверх на угол NCO, продвигая внутреннюю фазу после каждого отсчёта.
- [`audio\dsp\nco_crcf_mix_down`](../../docs/core_catalog/bindings/audio.lm2#L7420) — Сдвинуть фазу входного отсчёта вниз на угол NCO.
- [`audio\dsp\nco_crcf_mix_up`](../../docs/core_catalog/bindings/audio.lm2#L7425) — Сдвинуть фазу входного отсчёта вверх на угол NCO.
- [`audio\dsp\nco_crcf_pll_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L5725) — Задать ширину полосы внутренней петли фазовой синхронизации.
- [`audio\dsp\nco_crcf_pll_step`](../../docs/core_catalog/bindings/audio.lm2#L5852) — Скорректировать фазу и частоту внутренней PLL по входной фазовой ошибке и коэффициентам заданной ширины полосы.
- [`audio\dsp\nco_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L17969) — Вывести внутренние данные NCO в `stdout`.
- [`audio\dsp\nco_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L17974) — Обнулить фазу и частоту, сбросить фильтр петли фазовой синхронизации.
- [`audio\dsp\nco_crcf_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L5904) — Задать частоту NCO в радианах на отсчёт.
- [`audio\dsp\nco_crcf_set_phase`](../../docs/core_catalog/bindings/audio.lm2#L6158) — Задать фазу NCO в радианах.
- [`audio\dsp\nco_crcf_set_vcodirect_frequency`](../../docs/core_catalog/bindings/audio.lm2#L7226) — Задать частоту NCO как долю частоты отсчётов `n/m`.
- [`audio\dsp\nco_crcf_sin`](../../docs/core_catalog/bindings/audio.lm2#L17979) — Вычислить синус внутренней фазы.
- [`audio\dsp\nco_crcf_sincos`](../../docs/core_catalog/bindings/audio.lm2#L8569) — Вычислить синус и косинус внутренней фазы.
- [`audio\dsp\nco_crcf_step`](../../docs/core_catalog/bindings/audio.lm2#L17984) — Увеличить фазу на внутренний шаг, заданный частотой.


<a id="family-dsp-polynomial"></a>
### Полиномы

| Аргументы | Назначение и использование |
| --- | --- |
| `_p`, `_k` | Коэффициенты полинома и их число; степень равна `_k − 1`. |
| `_roots` | Массив для `_k − 1` комплексных корней. |

- [`audio\dsp\poly_findroots_durandkerner`](../../docs/core_catalog/bindings/audio.lm2#L11805) — Найти комплексные корни полинома методом Durand–Kerner.
- [`audio\dsp\polyc_findroots_durandkerner`](../../docs/core_catalog/bindings/audio.lm2#L13046) — Найти комплексные корни полинома методом Durand–Kerner.
- [`audio\dsp\polycf_findroots_durandkerner`](../../docs/core_catalog/bindings/audio.lm2#L13056) — Найти комплексные корни полинома методом Durand–Kerner.
- [`audio\dsp\polyf_findroots_durandkerner`](../../docs/core_catalog/bindings/audio.lm2#L11815) — Найти комплексные корни полинома методом Durand–Kerner.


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

- [`audio\dsp\symstreamcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L19174) — Рекурсивно скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\symstreamcf_create`](../../docs/core_catalog/bindings/audio.lm2#L14952) — Создать поток символов с параметрами по умолчанию.
- [`audio\dsp\symstreamcf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L5410) — Создать поток символов с линейной модуляцией.
- [`audio\dsp\symstreamcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L19179) — Удалить поток символов и освободить всю внутреннюю память.
- [`audio\dsp\symstreamcf_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L19184) — Получить коэффициент избыточной полосы внутреннего фильтра.
- [`audio\dsp\symstreamcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L19189) — Получить задержку в отсчётах.
- [`audio\dsp\symstreamcf_get_ftype`](../../docs/core_catalog/bindings/audio.lm2#L19194) — Получить тип внутреннего фильтра.
- [`audio\dsp\symstreamcf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L19199) — Получить внутреннее линейное усиление до интерполяции.
- [`audio\dsp\symstreamcf_get_k`](../../docs/core_catalog/bindings/audio.lm2#L19204) — Получить внутреннее число отсчётов на символ.
- [`audio\dsp\symstreamcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L19209) — Получить полудлину внутреннего фильтра.
- [`audio\dsp\symstreamcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L19214) — Получить число отсчётов, уже созданных объектом.
- [`audio\dsp\symstreamcf_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L19219) — Получить внутреннюю схему линейной модуляции.
- [`audio\dsp\symstreamcf_print`](../../docs/core_catalog/bindings/audio.lm2#L19224) — Вывести параметры потока символов.
- [`audio\dsp\symstreamcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L19229) — Сбросить внутреннее состояние потока символов.
- [`audio\dsp\symstreamcf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L6068) — Задать внутреннее линейное усиление до интерполяции.
- [`audio\dsp\symstreamcf_set_scheme`](../../docs/core_catalog/bindings/audio.lm2#L7046) — Задать внутреннюю схему линейной модуляции, сохранив параметры интерполирующего фильтра.
- [`audio\dsp\symstreamcf_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L9806) — Записать блок отсчётов в выходной буфер.
- [`audio\dsp\symstreamrcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L19234) — Рекурсивно скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\symstreamrcf_create`](../../docs/core_catalog/bindings/audio.lm2#L14957) — Создать поток символов с параметрами по умолчанию.
- [`audio\dsp\symstreamrcf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L5224) — Создать поток символов с линейной модуляцией.
- [`audio\dsp\symstreamrcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L19239) — Удалить поток символов и освободить всю внутреннюю память.
- [`audio\dsp\symstreamrcf_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L19244) — Получить коэффициент избыточной полосы внутреннего фильтра.
- [`audio\dsp\symstreamrcf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L19249) — Получить внутреннюю ширину полосы сигнала — символьную скорость.
- [`audio\dsp\symstreamrcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L19254) — Получить задержку в отсчётах.
- [`audio\dsp\symstreamrcf_get_ftype`](../../docs/core_catalog/bindings/audio.lm2#L19259) — Получить тип внутреннего фильтра.
- [`audio\dsp\symstreamrcf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L19264) — Получить внутреннее линейное усиление до интерполяции.
- [`audio\dsp\symstreamrcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L19269) — Получить полудлину внутреннего фильтра.
- [`audio\dsp\symstreamrcf_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L19274) — Получить внутреннюю схему линейной модуляции.
- [`audio\dsp\symstreamrcf_print`](../../docs/core_catalog/bindings/audio.lm2#L19279) — Вывести параметры потока символов.
- [`audio\dsp\symstreamrcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L19284) — Сбросить внутреннее состояние потока символов.
- [`audio\dsp\symstreamrcf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L6073) — Задать внутреннее линейное усиление до интерполяции.
- [`audio\dsp\symstreamrcf_set_scheme`](../../docs/core_catalog/bindings/audio.lm2#L7051) — Задать внутреннюю схему линейной модуляции, сохранив параметры интерполирующего фильтра.
- [`audio\dsp\symstreamrcf_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L9811) — Записать блок отсчётов в выходной буфер.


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

- [`audio\dsp\synth_crcf_adjust_frequency`](../../docs/core_catalog/bindings/audio.lm2#L5836)
- [`audio\dsp\synth_crcf_adjust_phase`](../../docs/core_catalog/bindings/audio.lm2#L5867)
- [`audio\dsp\synth_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L12703)
- [`audio\dsp\synth_crcf_despread`](../../docs/core_catalog/bindings/audio.lm2#L9731)
- [`audio\dsp\synth_crcf_despread_triple`](../../docs/core_catalog/bindings/audio.lm2#L9746)
- [`audio\dsp\synth_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L19509)
- [`audio\dsp\synth_crcf_get_current`](../../docs/core_catalog/bindings/audio.lm2#L19514)
- [`audio\dsp\synth_crcf_get_frequency`](../../docs/core_catalog/bindings/audio.lm2#L19519) — Прочитать, задать или скорректировать внутреннюю частоту или фазу.
- [`audio\dsp\synth_crcf_get_half_next`](../../docs/core_catalog/bindings/audio.lm2#L19524)
- [`audio\dsp\synth_crcf_get_half_previous`](../../docs/core_catalog/bindings/audio.lm2#L19529)
- [`audio\dsp\synth_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L19534)
- [`audio\dsp\synth_crcf_get_phase`](../../docs/core_catalog/bindings/audio.lm2#L19539)
- [`audio\dsp\synth_crcf_mix_block_down`](../../docs/core_catalog/bindings/audio.lm2#L9505) — Сдвинуть фазу входного вектора вниз на угол SYNTH с продвижением фазы.
- [`audio\dsp\synth_crcf_mix_block_up`](../../docs/core_catalog/bindings/audio.lm2#L9510) — Сдвинуть фазу входного вектора вверх на угол SYNTH с продвижением фазы.
- [`audio\dsp\synth_crcf_mix_down`](../../docs/core_catalog/bindings/audio.lm2#L7440) — Сдвинуть фазу входного отсчёта вниз на угол SYNTH без продвижения фазы синтезатора.
- [`audio\dsp\synth_crcf_mix_up`](../../docs/core_catalog/bindings/audio.lm2#L7445) — Сдвинуть фазу входного отсчёта вверх на угол SYNTH без продвижения фазы синтезатора.
- [`audio\dsp\synth_crcf_pll_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L5683)
- [`audio\dsp\synth_crcf_pll_step`](../../docs/core_catalog/bindings/audio.lm2#L5872)
- [`audio\dsp\synth_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L19544)
- [`audio\dsp\synth_crcf_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L5915)
- [`audio\dsp\synth_crcf_set_phase`](../../docs/core_catalog/bindings/audio.lm2#L6173)
- [`audio\dsp\synth_crcf_spread`](../../docs/core_catalog/bindings/audio.lm2#L7450)
- [`audio\dsp\synth_crcf_step`](../../docs/core_catalog/bindings/audio.lm2#L19549)


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
