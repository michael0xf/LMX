# Осцилляторы и генерация сигналов

Осцилляторы и генерация сигналов — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Группа: `audio\dsp`.

Осциллятор хранит фазу и частоту и выдаёт следующий отсчёт или блок. NCO также смешивает входной сигнал с собственной фазой; генераторы потоков собирают последовательности символов и несколько источников.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-oscillators"></a>
## Осцилляторы и генерация сигналов


<a id="family-dsp-noise"></a>
### Случайные отсчёты и распределения

- `audio\dsp\awgn`
- `audio\dsp\cawgn`
- `audio\dsp\crandnf`
- `audio\dsp\randexpf` — Сгенерировать экспоненциальную случайную величину с плотностью `f(x) = λ exp(-λx)`, где `λ > 0`, `x ≥ 0`.
- `audio\dsp\randexpf_cdf`
- `audio\dsp\randexpf_pdf`
- `audio\dsp\randf` — Сгенерировать равномерное случайное число в `[0,1)`.
- `audio\dsp\randf_cdf`
- `audio\dsp\randf_pdf`
- `audio\dsp\randgammaf`
- `audio\dsp\randgammaf_cdf`
- `audio\dsp\randgammaf_pdf`
- `audio\dsp\randnakmf` — Сгенерировать случайную величину Nakagami-m с плотностью `f(x) = 2/Gamma(m) · (m/omega)^m · x^(2m-1) · exp(-(m/omega)x²)`.
- `audio\dsp\randnakmf_cdf`
- `audio\dsp\randnakmf_pdf`
- `audio\dsp\randnf` — Сгенерировать нормально распределённое случайное число `N(0,1)`.
- `audio\dsp\randnf_cdf`
- `audio\dsp\randnf_pdf`
- `audio\dsp\randricekf` — Сгенерировать случайную величину Rice-K с параметрами формы `K` и разброса `omega`; `s = sqrt(omega*K/(K+1))`, `sigma = sqrt(0.5*omega/(K+1))`, `x ≥ 0`.
- `audio\dsp\randricekf_cdf`
- `audio\dsp\randricekf_pdf`
- `audio\dsp\randuf` — Сгенерировать равномерное случайное число в `[a,b)`.
- `audio\dsp\randuf_cdf`
- `audio\dsp\randuf_pdf`
- `audio\dsp\randweibf` — Сгенерировать величину Weibull с параметрами формы `alpha`, масштаба `beta` и положения `gamma`.
- `audio\dsp\randweibf_cdf`
- `audio\dsp\randweibf_pdf`


<a id="family-dsp-channel"></a>
### Модель канала

- `audio\dsp\channel_cccf_add_awgn` — Добавить к каналу белый гауссовский шум.


<a id="family-dsp-dds"></a>
### Синтез и перенос частоты DDS

- `audio\dsp\dds_cccf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\dds_cccf_create` — Создать цифровой синтезатор.
- `audio\dsp\dds_cccf_destroy` — Удалить цифровой синтезатор.
- `audio\dsp\dds_cccf_get_num_stages` — Получить число полуполосных ступеней DDS.
- `audio\dsp\dds_cccf_get_scale` — Получить масштаб выходных данных синтезатора.
- `audio\dsp\dds_cccf_print` — Вывести внутренние данные синтезатора.
- `audio\dsp\dds_cccf_reset` — Сбросить внутреннее состояние синтезатора.
- `audio\dsp\dds_cccf_set_scale` — Задать масштаб выходных данных синтезатора.


<a id="family-dsp-modem"></a>
### Символьная модуляция

- `audio\dsp\modem_gen_rand_sym` — Сгенерировать случайный символ для модуляции.
- `audio\dsp\modemcf_gen_rand_sym` — Сгенерировать случайный символ для модуляции.


<a id="family-dsp-msource"></a>
### Несколько источников сигнала

- `audio\dsp\msourcecf_add_chirp` — Добавить сигнал с изменяемой частотой и вернуть его идентификатор.
- `audio\dsp\msourcecf_add_fsk` — Добавить источник FSK-сигнала и вернуть его идентификатор.
- `audio\dsp\msourcecf_add_gmsk` — Добавить источник сигнала GMSK и вернуть его идентификатор.
- `audio\dsp\msourcecf_add_modem` — Добавить источник сигнала модема и вернуть его идентификатор.
- `audio\dsp\msourcecf_add_noise` — Добавить источник шума и вернуть его идентификатор.
- `audio\dsp\msourcecf_add_tone` — Добавить тональный сигнал и вернуть его идентификатор.
- `audio\dsp\msourcecf_add_user` — Добавить пользовательский генератор сигнала.
- `audio\dsp\msourcecf_copy` — Рекурсивно скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\msourcecf_create` — Создать `msource`, задав параметры разделителя каналов.
- `audio\dsp\msourcecf_create_default` — Создать `msource` с параметрами `M = 1200`, `m = 4`, `as = 60`.
- `audio\dsp\msourcecf_destroy`
- `audio\dsp\msourcecf_disable` — Отключить источник сигнала по идентификатору.
- `audio\dsp\msourcecf_enable` — Включить источник сигнала по идентификатору.
- `audio\dsp\msourcecf_get_frequency` — Получить смещение несущей сигнала.
- `audio\dsp\msourcecf_get_gain` — Получить усиление сигнала в децибелах.
- `audio\dsp\msourcecf_get_num_samples` — Получить число отсчётов, уже созданных объектом.
- `audio\dsp\msourcecf_get_num_samples_source` — Получить число отсчётов, уже созданных указанным источником.
- `audio\dsp\msourcecf_print`
- `audio\dsp\msourcecf_remove` — Удалить сигнал по идентификатору; вернуть `0` при успехе.
- `audio\dsp\msourcecf_reset`
- `audio\dsp\msourcecf_set_frequency` — Задать смещение несущей сигнала.
- `audio\dsp\msourcecf_set_gain` — Задать усиление сигнала в децибелах.
- `audio\dsp\msourcecf_write_samples` — Записать блок отсчётов в выходной буфер.


<a id="family-dsp-nco"></a>
### Фаза, частота и смешивание

- `audio\dsp\nco_crcf_adjust_frequency` — Изменить частоту NCO на заданный шаг в радианах на отсчёт.
- `audio\dsp\nco_crcf_adjust_phase` — Изменить фазу NCO на `Δφ` радиан.
- `audio\dsp\nco_crcf_cexpf` — Вычислить комплексную экспоненту по внутренней фазе.
- `audio\dsp\nco_crcf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\nco_crcf_cos` — Вычислить косинус внутренней фазы.
- `audio\dsp\nco_crcf_create` — Создать NCO с фазой в формате с фиксированной или плавающей точкой.
- `audio\dsp\nco_crcf_destroy` — Удалить NCO и освободить всю внутреннюю память.
- `audio\dsp\nco_crcf_get_frequency` — Получить частоту NCO в радианах на отсчёт.
- `audio\dsp\nco_crcf_get_phase` — Получить фазу NCO в радианах.
- `audio\dsp\nco_crcf_get_vcodirect_frequency` — Получить частоту NCO как долю частоты отсчётов `n/m`.
- `audio\dsp\nco_crcf_mix_block_down` — Сдвинуть фазу входного вектора вниз на угол NCO, продвигая внутреннюю фазу после каждого отсчёта.
- `audio\dsp\nco_crcf_mix_block_up` — Сдвинуть фазу входного вектора вверх на угол NCO, продвигая внутреннюю фазу после каждого отсчёта.
- `audio\dsp\nco_crcf_mix_down` — Сдвинуть фазу входного отсчёта вниз на угол NCO.
- `audio\dsp\nco_crcf_mix_up` — Сдвинуть фазу входного отсчёта вверх на угол NCO.
- `audio\dsp\nco_crcf_pll_set_bandwidth` — Задать ширину полосы внутренней петли фазовой синхронизации.
- `audio\dsp\nco_crcf_pll_step` — Скорректировать фазу и частоту внутренней PLL по входной фазовой ошибке и коэффициентам заданной ширины полосы.
- `audio\dsp\nco_crcf_print` — Вывести внутренние данные NCO в `stdout`.
- `audio\dsp\nco_crcf_reset` — Обнулить фазу и частоту, сбросить фильтр петли фазовой синхронизации.
- `audio\dsp\nco_crcf_set_frequency` — Задать частоту NCO в радианах на отсчёт.
- `audio\dsp\nco_crcf_set_phase` — Задать фазу NCO в радианах.
- `audio\dsp\nco_crcf_set_vcodirect_frequency` — Задать частоту NCO как долю частоты отсчётов `n/m`.
- `audio\dsp\nco_crcf_sin` — Вычислить синус внутренней фазы.
- `audio\dsp\nco_crcf_sincos` — Вычислить синус и косинус внутренней фазы.
- `audio\dsp\nco_crcf_step` — Увеличить фазу на внутренний шаг, заданный частотой.


<a id="family-dsp-polynomial"></a>
### Полиномы

- `audio\dsp\poly_findroots_durandkerner` — Найти комплексные корни полинома методом Durand–Kerner.
- `audio\dsp\polyc_findroots_durandkerner` — Найти комплексные корни полинома методом Durand–Kerner.
- `audio\dsp\polycf_findroots_durandkerner` — Найти комплексные корни полинома методом Durand–Kerner.
- `audio\dsp\polyf_findroots_durandkerner` — Найти комплексные корни полинома методом Durand–Kerner.


<a id="family-dsp-symstream"></a>
### Поток модулированных символов

- `audio\dsp\symstreamcf_copy` — Рекурсивно скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\symstreamcf_create` — Создать поток символов с параметрами по умолчанию.
- `audio\dsp\symstreamcf_create_linear` — Создать поток символов с линейной модуляцией.
- `audio\dsp\symstreamcf_destroy` — Удалить поток символов и освободить всю внутреннюю память.
- `audio\dsp\symstreamcf_get_beta` — Получить коэффициент избыточной полосы внутреннего фильтра.
- `audio\dsp\symstreamcf_get_delay` — Получить задержку в отсчётах.
- `audio\dsp\symstreamcf_get_ftype` — Получить тип внутреннего фильтра.
- `audio\dsp\symstreamcf_get_gain` — Получить внутреннее линейное усиление до интерполяции.
- `audio\dsp\symstreamcf_get_k` — Получить внутреннее число отсчётов на символ.
- `audio\dsp\symstreamcf_get_m` — Получить полудлину внутреннего фильтра.
- `audio\dsp\symstreamcf_get_num_samples_total` — Получить число отсчётов, уже созданных объектом.
- `audio\dsp\symstreamcf_get_scheme` — Получить внутреннюю схему линейной модуляции.
- `audio\dsp\symstreamcf_print` — Вывести параметры потока символов.
- `audio\dsp\symstreamcf_reset` — Сбросить внутреннее состояние потока символов.
- `audio\dsp\symstreamcf_set_gain` — Задать внутреннее линейное усиление до интерполяции.
- `audio\dsp\symstreamcf_set_scheme` — Задать внутреннюю схему линейной модуляции, сохранив параметры интерполирующего фильтра.
- `audio\dsp\symstreamcf_write_samples` — Записать блок отсчётов в выходной буфер.
- `audio\dsp\symstreamrcf_copy` — Рекурсивно скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\symstreamrcf_create` — Создать поток символов с параметрами по умолчанию.
- `audio\dsp\symstreamrcf_create_linear` — Создать поток символов с линейной модуляцией.
- `audio\dsp\symstreamrcf_destroy` — Удалить поток символов и освободить всю внутреннюю память.
- `audio\dsp\symstreamrcf_get_beta` — Получить коэффициент избыточной полосы внутреннего фильтра.
- `audio\dsp\symstreamrcf_get_bw` — Получить внутреннюю ширину полосы сигнала — символьную скорость.
- `audio\dsp\symstreamrcf_get_delay` — Получить задержку в отсчётах.
- `audio\dsp\symstreamrcf_get_ftype` — Получить тип внутреннего фильтра.
- `audio\dsp\symstreamrcf_get_gain` — Получить внутреннее линейное усиление до интерполяции.
- `audio\dsp\symstreamrcf_get_m` — Получить полудлину внутреннего фильтра.
- `audio\dsp\symstreamrcf_get_scheme` — Получить внутреннюю схему линейной модуляции.
- `audio\dsp\symstreamrcf_print` — Вывести параметры потока символов.
- `audio\dsp\symstreamrcf_reset` — Сбросить внутреннее состояние потока символов.
- `audio\dsp\symstreamrcf_set_gain` — Задать внутреннее линейное усиление до интерполяции.
- `audio\dsp\symstreamrcf_set_scheme` — Задать внутреннюю схему линейной модуляции, сохранив параметры интерполирующего фильтра.
- `audio\dsp\symstreamrcf_write_samples` — Записать блок отсчётов в выходной буфер.


<a id="family-dsp-synth"></a>
### Синтез частоты

- `audio\dsp\synth_crcf_adjust_frequency`
- `audio\dsp\synth_crcf_adjust_phase`
- `audio\dsp\synth_crcf_create`
- `audio\dsp\synth_crcf_despread`
- `audio\dsp\synth_crcf_despread_triple`
- `audio\dsp\synth_crcf_destroy`
- `audio\dsp\synth_crcf_get_current`
- `audio\dsp\synth_crcf_get_frequency` — Прочитать, задать или скорректировать внутреннюю частоту или фазу.
- `audio\dsp\synth_crcf_get_half_next`
- `audio\dsp\synth_crcf_get_half_previous`
- `audio\dsp\synth_crcf_get_length`
- `audio\dsp\synth_crcf_get_phase`
- `audio\dsp\synth_crcf_mix_block_down` — Сдвинуть фазу входного вектора вниз на угол SYNTH с продвижением фазы.
- `audio\dsp\synth_crcf_mix_block_up` — Сдвинуть фазу входного вектора вверх на угол SYNTH с продвижением фазы.
- `audio\dsp\synth_crcf_mix_down` — Сдвинуть фазу входного отсчёта вниз на угол SYNTH без продвижения фазы синтезатора.
- `audio\dsp\synth_crcf_mix_up` — Сдвинуть фазу входного отсчёта вверх на угол SYNTH без продвижения фазы синтезатора.
- `audio\dsp\synth_crcf_pll_set_bandwidth`
- `audio\dsp\synth_crcf_pll_step`
- `audio\dsp\synth_crcf_reset`
- `audio\dsp\synth_crcf_set_frequency`
- `audio\dsp\synth_crcf_set_phase`
- `audio\dsp\synth_crcf_spread`
- `audio\dsp\synth_crcf_step`


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
