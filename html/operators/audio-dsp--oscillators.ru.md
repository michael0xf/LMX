# Осцилляторы и генерация сигналов

Осцилляторы и генерация сигналов — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Группа: `audio\dsp`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | [Каталог](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx) |

<a id="purpose-oscillators"></a>
## Осцилляторы и генерация сигналов

- [`audio\dsp\awgn`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L548)
- [`audio\dsp\cawgn`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L606)
- [`audio\dsp\channel_cccf_add_awgn`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L641) — Добавить к каналу белый гауссовский шум.
- [`audio\dsp\crandnf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L701)
- [`audio\dsp\dds_cccf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L715) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\dds_cccf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L716) — Создать цифровой синтезатор.
- [`audio\dsp\dds_cccf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L718) — Удалить цифровой синтезатор.
- [`audio\dsp\dds_cccf_get_num_stages`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L721) — Получить число полуполосных ступеней DDS.
- [`audio\dsp\dds_cccf_get_scale`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L722) — Получить масштаб выходных данных синтезатора.
- [`audio\dsp\dds_cccf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L724) — Вывести внутренние данные синтезатора.
- [`audio\dsp\dds_cccf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L725) — Сбросить внутреннее состояние синтезатора.
- [`audio\dsp\dds_cccf_set_scale`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L726) — Задать масштаб выходных данных синтезатора.
- [`audio\dsp\modem_gen_rand_sym`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1932) — Сгенерировать случайный символ для модуляции.
- [`audio\dsp\modemcf_gen_rand_sym`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1948) — Сгенерировать случайный символ для модуляции.
- [`audio\dsp\msourcecf_add_chirp`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1974) — Добавить сигнал с изменяемой частотой и вернуть его идентификатор.
- [`audio\dsp\msourcecf_add_fsk`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1975) — Добавить источник FSK-сигнала и вернуть его идентификатор.
- [`audio\dsp\msourcecf_add_gmsk`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1976) — Добавить источник сигнала GMSK и вернуть его идентификатор.
- [`audio\dsp\msourcecf_add_modem`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1977) — Добавить источник сигнала модема и вернуть его идентификатор.
- [`audio\dsp\msourcecf_add_noise`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1978) — Добавить источник шума и вернуть его идентификатор.
- [`audio\dsp\msourcecf_add_tone`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1979) — Добавить тональный сигнал и вернуть его идентификатор.
- [`audio\dsp\msourcecf_add_user`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1980) — Добавить пользовательский генератор сигнала.
- [`audio\dsp\msourcecf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1982) — Рекурсивно скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\msourcecf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1983) — Создать `msource`, задав параметры разделителя каналов.
- [`audio\dsp\msourcecf_create_default`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1984) — Создать `msource` с параметрами `M = 1200`, `m = 4`, `as = 60`.
- [`audio\dsp\msourcecf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1985)
- [`audio\dsp\msourcecf_disable`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1986) — Отключить источник сигнала по идентификатору.
- [`audio\dsp\msourcecf_enable`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1987) — Включить источник сигнала по идентификатору.
- [`audio\dsp\msourcecf_get_frequency`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1988) — Получить смещение несущей сигнала.
- [`audio\dsp\msourcecf_get_gain`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1989) — Получить усиление сигнала в децибелах.
- [`audio\dsp\msourcecf_get_num_samples`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1990) — Получить число отсчётов, уже созданных объектом.
- [`audio\dsp\msourcecf_get_num_samples_source`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1991) — Получить число отсчётов, уже созданных указанным источником.
- [`audio\dsp\msourcecf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1992)
- [`audio\dsp\msourcecf_remove`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1993) — Удалить сигнал по идентификатору; вернуть `0` при успехе.
- [`audio\dsp\msourcecf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1994)
- [`audio\dsp\msourcecf_set_frequency`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1995) — Задать смещение несущей сигнала.
- [`audio\dsp\msourcecf_set_gain`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1996) — Задать усиление сигнала в децибелах.
- [`audio\dsp\msourcecf_write_samples`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1997) — Записать блок отсчётов в выходной буфер.
- [`audio\dsp\nco_crcf_adjust_frequency`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2055) — Изменить частоту NCO на заданный шаг в радианах на отсчёт.
- [`audio\dsp\nco_crcf_adjust_phase`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2056) — Изменить фазу NCO на `Δφ` радиан.
- [`audio\dsp\nco_crcf_cexpf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2057) — Вычислить комплексную экспоненту по внутренней фазе.
- [`audio\dsp\nco_crcf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2058) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\nco_crcf_cos`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2059) — Вычислить косинус внутренней фазы.
- [`audio\dsp\nco_crcf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2060) — Создать NCO с фазой в формате с фиксированной или плавающей точкой.
- [`audio\dsp\nco_crcf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2061) — Удалить NCO и освободить всю внутреннюю память.
- [`audio\dsp\nco_crcf_get_frequency`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2062) — Получить частоту NCO в радианах на отсчёт.
- [`audio\dsp\nco_crcf_get_phase`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2063) — Получить фазу NCO в радианах.
- [`audio\dsp\nco_crcf_get_vcodirect_frequency`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2064) — Получить частоту NCO как долю частоты отсчётов `n/m`.
- [`audio\dsp\nco_crcf_mix_block_down`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2065) — Сдвинуть фазу входного вектора вниз на угол NCO, продвигая внутреннюю фазу после каждого отсчёта.
- [`audio\dsp\nco_crcf_mix_block_up`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2066) — Сдвинуть фазу входного вектора вверх на угол NCO, продвигая внутреннюю фазу после каждого отсчёта.
- [`audio\dsp\nco_crcf_mix_down`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2067) — Сдвинуть фазу входного отсчёта вниз на угол NCO.
- [`audio\dsp\nco_crcf_mix_up`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2068) — Сдвинуть фазу входного отсчёта вверх на угол NCO.
- [`audio\dsp\nco_crcf_pll_set_bandwidth`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2069) — Задать ширину полосы внутренней петли фазовой синхронизации.
- [`audio\dsp\nco_crcf_pll_step`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2070) — Скорректировать фазу и частоту внутренней PLL по входной фазовой ошибке и коэффициентам заданной ширины полосы.
- [`audio\dsp\nco_crcf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2071) — Вывести внутренние данные NCO в `stdout`.
- [`audio\dsp\nco_crcf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2072) — Обнулить фазу и частоту, сбросить фильтр петли фазовой синхронизации.
- [`audio\dsp\nco_crcf_set_frequency`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2073) — Задать частоту NCO в радианах на отсчёт.
- [`audio\dsp\nco_crcf_set_phase`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2074) — Задать фазу NCO в радианах.
- [`audio\dsp\nco_crcf_set_vcodirect_frequency`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2075) — Задать частоту NCO как долю частоты отсчётов `n/m`.
- [`audio\dsp\nco_crcf_sin`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2076) — Вычислить синус внутренней фазы.
- [`audio\dsp\nco_crcf_sincos`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2077) — Вычислить синус и косинус внутренней фазы.
- [`audio\dsp\nco_crcf_step`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2078) — Увеличить фазу на внутренний шаг, заданный частотой.
- [`audio\dsp\poly_findroots_durandkerner`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2174) — Найти комплексные корни полинома методом Durand–Kerner.
- [`audio\dsp\polyc_findroots_durandkerner`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2188) — Найти комплексные корни полинома методом Durand–Kerner.
- [`audio\dsp\polycf_findroots_durandkerner`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2202) — Найти комплексные корни полинома методом Durand–Kerner.
- [`audio\dsp\polyf_findroots_durandkerner`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2216) — Найти комплексные корни полинома методом Durand–Kerner.
- [`audio\dsp\randexpf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2351) — Сгенерировать экспоненциальную случайную величину с плотностью `f(x) = λ exp(-λx)`, где `λ > 0`, `x ≥ 0`.
- [`audio\dsp\randexpf_cdf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2352)
- [`audio\dsp\randexpf_pdf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2353)
- [`audio\dsp\randf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2354) — Сгенерировать равномерное случайное число в `[0,1)`.
- [`audio\dsp\randf_cdf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2355)
- [`audio\dsp\randf_pdf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2356)
- [`audio\dsp\randgammaf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2357)
- [`audio\dsp\randgammaf_cdf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2358)
- [`audio\dsp\randgammaf_pdf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2359)
- [`audio\dsp\randnakmf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2360) — Сгенерировать случайную величину Nakagami-m с плотностью `f(x) = 2/Gamma(m) · (m/omega)^m · x^(2m-1) · exp(-(m/omega)x²)`.
- [`audio\dsp\randnakmf_cdf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2361)
- [`audio\dsp\randnakmf_pdf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2362)
- [`audio\dsp\randnf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2363) — Сгенерировать нормально распределённое случайное число `N(0,1)`.
- [`audio\dsp\randnf_cdf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2364)
- [`audio\dsp\randnf_pdf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2365)
- [`audio\dsp\randricekf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2366) — Сгенерировать случайную величину Rice-K с параметрами формы `K` и разброса `omega`; `s = sqrt(omega*K/(K+1))`, `sigma = sqrt(0.5*omega/(K+1))`, `x ≥ 0`.
- [`audio\dsp\randricekf_cdf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2367)
- [`audio\dsp\randricekf_pdf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2368)
- [`audio\dsp\randuf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2369) — Сгенерировать равномерное случайное число в `[a,b)`.
- [`audio\dsp\randuf_cdf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2370)
- [`audio\dsp\randuf_pdf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2371)
- [`audio\dsp\randweibf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2372) — Сгенерировать величину Weibull с параметрами формы `alpha`, масштаба `beta` и положения `gamma`.
- [`audio\dsp\randweibf_cdf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2373)
- [`audio\dsp\randweibf_pdf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2374)
- [`audio\dsp\symstreamcf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2672) — Рекурсивно скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\symstreamcf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2673) — Создать поток символов с параметрами по умолчанию.
- [`audio\dsp\symstreamcf_create_linear`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2674) — Создать поток символов с линейной модуляцией.
- [`audio\dsp\symstreamcf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2675) — Удалить поток символов и освободить всю внутреннюю память.
- [`audio\dsp\symstreamcf_get_beta`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2676) — Получить коэффициент избыточной полосы внутреннего фильтра.
- [`audio\dsp\symstreamcf_get_delay`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2677) — Получить задержку в отсчётах.
- [`audio\dsp\symstreamcf_get_ftype`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2678) — Получить тип внутреннего фильтра.
- [`audio\dsp\symstreamcf_get_gain`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2679) — Получить внутреннее линейное усиление до интерполяции.
- [`audio\dsp\symstreamcf_get_k`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2680) — Получить внутреннее число отсчётов на символ.
- [`audio\dsp\symstreamcf_get_m`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2681) — Получить полудлину внутреннего фильтра.
- [`audio\dsp\symstreamcf_get_num_samples_total`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2682) — Получить число отсчётов, уже созданных объектом.
- [`audio\dsp\symstreamcf_get_scheme`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2683) — Получить внутреннюю схему линейной модуляции.
- [`audio\dsp\symstreamcf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2684) — Вывести параметры потока символов.
- [`audio\dsp\symstreamcf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2685) — Сбросить внутреннее состояние потока символов.
- [`audio\dsp\symstreamcf_set_gain`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2686) — Задать внутреннее линейное усиление до интерполяции.
- [`audio\dsp\symstreamcf_set_scheme`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2687) — Задать внутреннюю схему линейной модуляции, сохранив параметры интерполирующего фильтра.
- [`audio\dsp\symstreamcf_write_samples`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2688) — Записать блок отсчётов в выходной буфер.
- [`audio\dsp\symstreamrcf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2689) — Рекурсивно скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\symstreamrcf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2690) — Создать поток символов с параметрами по умолчанию.
- [`audio\dsp\symstreamrcf_create_linear`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2691) — Создать поток символов с линейной модуляцией.
- [`audio\dsp\symstreamrcf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2692) — Удалить поток символов и освободить всю внутреннюю память.
- [`audio\dsp\symstreamrcf_get_beta`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2693) — Получить коэффициент избыточной полосы внутреннего фильтра.
- [`audio\dsp\symstreamrcf_get_bw`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2694) — Получить внутреннюю ширину полосы сигнала — символьную скорость.
- [`audio\dsp\symstreamrcf_get_delay`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2695) — Получить задержку в отсчётах.
- [`audio\dsp\symstreamrcf_get_ftype`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2696) — Получить тип внутреннего фильтра.
- [`audio\dsp\symstreamrcf_get_gain`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2697) — Получить внутреннее линейное усиление до интерполяции.
- [`audio\dsp\symstreamrcf_get_m`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2698) — Получить полудлину внутреннего фильтра.
- [`audio\dsp\symstreamrcf_get_scheme`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2699) — Получить внутреннюю схему линейной модуляции.
- [`audio\dsp\symstreamrcf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2700) — Вывести параметры потока символов.
- [`audio\dsp\symstreamrcf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2701) — Сбросить внутреннее состояние потока символов.
- [`audio\dsp\symstreamrcf_set_gain`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2702) — Задать внутреннее линейное усиление до интерполяции.
- [`audio\dsp\symstreamrcf_set_scheme`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2703) — Задать внутреннюю схему линейной модуляции, сохранив параметры интерполирующего фильтра.
- [`audio\dsp\symstreamrcf_write_samples`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2704) — Записать блок отсчётов в выходной буфер.
- [`audio\dsp\synth_crcf_adjust_frequency`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2781)
- [`audio\dsp\synth_crcf_adjust_phase`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2782)
- [`audio\dsp\synth_crcf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2783)
- [`audio\dsp\synth_crcf_despread`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2784)
- [`audio\dsp\synth_crcf_despread_triple`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2785)
- [`audio\dsp\synth_crcf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2786)
- [`audio\dsp\synth_crcf_get_current`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2787)
- [`audio\dsp\synth_crcf_get_frequency`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2788) — Прочитать, задать или скорректировать внутреннюю частоту или фазу.
- [`audio\dsp\synth_crcf_get_half_next`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2789)
- [`audio\dsp\synth_crcf_get_half_previous`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2790)
- [`audio\dsp\synth_crcf_get_length`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2791)
- [`audio\dsp\synth_crcf_get_phase`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2792)
- [`audio\dsp\synth_crcf_mix_block_down`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2793) — Сдвинуть фазу входного вектора вниз на угол SYNTH с продвижением фазы.
- [`audio\dsp\synth_crcf_mix_block_up`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2794) — Сдвинуть фазу входного вектора вверх на угол SYNTH с продвижением фазы.
- [`audio\dsp\synth_crcf_mix_down`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2795) — Сдвинуть фазу входного отсчёта вниз на угол SYNTH без продвижения фазы синтезатора.
- [`audio\dsp\synth_crcf_mix_up`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2796) — Сдвинуть фазу входного отсчёта вверх на угол SYNTH без продвижения фазы синтезатора.
- [`audio\dsp\synth_crcf_pll_set_bandwidth`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2797)
- [`audio\dsp\synth_crcf_pll_step`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2798)
- [`audio\dsp\synth_crcf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2799)
- [`audio\dsp\synth_crcf_set_frequency`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2800)
- [`audio\dsp\synth_crcf_set_phase`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2801)
- [`audio\dsp\synth_crcf_spread`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2802)
- [`audio\dsp\synth_crcf_step`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2803)

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
