# Изменение частоты дискретизации

Изменение частоты дискретизации — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Resampling меняет частоту дискретизации. Интерполяция увеличивает число отсчётов, децимация уменьшает, а рациональный преобразователь использует отношение двух целых чисел. Для произвольного отношения учитывается фактически полученное число выходных отсчётов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L5157) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-resampling"></a>
## Изменение частоты дискретизации

Изменение частоты дискретизации с интерполяцией и децимацией.


<a id="family-dsp-dds"></a>
### Синтез и перенос частоты DDS

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y` | DDS-decimator принимает `2^num_stages` входных отсчётов и записывает один; interpolator принимает один и записывает `2^num_stages`. |

- [`audio\dsp\dds_cccf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L46329) — Выполнить DDS в режиме децимации.
- [`audio\dsp\dds_cccf_get_delay_decim`](../../docs/core_catalog/bindings/audio.lm2#L46331) — Получить задержку в отсчётах в режиме децимации.
- [`audio\dsp\dds_cccf_get_delay_interp`](../../docs/core_catalog/bindings/audio.lm2#L46332) — Получить задержку в отсчётах в режиме интерполяции.
- [`audio\dsp\dds_cccf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L46335) — Выполнить DDS в режиме интерполяции.


<a id="family-dsp-equalizer"></a>
### Адаптивные эквалайзеры

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_k` | Эквалайзер принимает `_k` входных отсчётов, сдвигает историю и записывает один выходной `_y`. |

- [`audio\dsp\eqlms_cccf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L46430) — Применить эквалайзер в режиме децимации.
- [`audio\dsp\eqlms_rrrf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L46452) — Применить эквалайзер в режиме децимации.


<a id="family-dsp-msresamp"></a>
### Многоступенчатое изменение частоты

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_r`, `_type`, `_num_stages` | Отношение output/input либо направление и число каскадов с отношением `2^_num_stages`. |
| `_x`, `_nx`, `_y`, `_ny` | Вход из `_nx` отсчётов, выходной буфер и место для фактически записанного числа `_ny`. |
| `_num_input` | Число будущих входных отсчётов для расчёта требуемой вместимости выхода. |
| `_fc`, `_f0`, `_as` | Частота/полоса нормированы к частоте дискретизации; подавление `_as`/`_As` и неравномерность `_ap` задаются в dB. |

- [`audio\dsp\msresamp2_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47589) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\msresamp2_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L47590) — Создать многоступенчатый полуполосный ресемплер в режиме дециматора или интерполятора.
- [`audio\dsp\msresamp2_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47591) — Удалить многоступенчатый полуполосный ресемплер и освободить всю внутреннюю память.
- [`audio\dsp\msresamp2_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47592) — Выполнить многоступенчатый ресемплинг с коэффициентом `M = 2^num_stages`.
- [`audio\dsp\msresamp2_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L47593) — Получить групповую задержку в выходных отсчётах.
- [`audio\dsp\msresamp2_cccf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L47594) — Получить число ступеней полуполосного ресемплинга.
- [`audio\dsp\msresamp2_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L47595) — Получить коэффициент многоступенчатого полуполосного ресемплинга.
- [`audio\dsp\msresamp2_cccf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L47596) — Получить тип ресемплинга: `LIQUID_RESAMP_DECIM` или `LIQUID_RESAMP_INTERP`.
- [`audio\dsp\msresamp2_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L47597) — Вывести внутренние данные многоступенчатого ресемплера в `stdout`.
- [`audio\dsp\msresamp2_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47598) — Сбросить внутреннее состояние многоступенчатого ресемплера.
- [`audio\dsp\msresamp2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47599) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\msresamp2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L47600) — Создать многоступенчатый полуполосный ресемплер в режиме дециматора или интерполятора.
- [`audio\dsp\msresamp2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47601) — Удалить многоступенчатый полуполосный ресемплер и освободить всю внутреннюю память.
- [`audio\dsp\msresamp2_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47602) — Выполнить многоступенчатый ресемплинг с коэффициентом `M = 2^num_stages`.
- [`audio\dsp\msresamp2_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L47603) — Получить групповую задержку в выходных отсчётах.
- [`audio\dsp\msresamp2_crcf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L47604) — Получить число ступеней полуполосного ресемплинга.
- [`audio\dsp\msresamp2_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L47605) — Получить коэффициент многоступенчатого полуполосного ресемплинга.
- [`audio\dsp\msresamp2_crcf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L47606) — Получить тип ресемплинга: `LIQUID_RESAMP_DECIM` или `LIQUID_RESAMP_INTERP`.
- [`audio\dsp\msresamp2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L47607) — Вывести внутренние данные многоступенчатого ресемплера в `stdout`.
- [`audio\dsp\msresamp2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47608) — Сбросить внутреннее состояние многоступенчатого ресемплера.
- [`audio\dsp\msresamp2_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47609) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\msresamp2_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L47610) — Создать многоступенчатый полуполосный ресемплер в режиме дециматора или интерполятора.
- [`audio\dsp\msresamp2_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47611) — Удалить многоступенчатый полуполосный ресемплер и освободить всю внутреннюю память.
- [`audio\dsp\msresamp2_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47612) — Выполнить многоступенчатый ресемплинг с коэффициентом `M = 2^num_stages`.
- [`audio\dsp\msresamp2_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L47613) — Получить групповую задержку в выходных отсчётах.
- [`audio\dsp\msresamp2_rrrf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L47614) — Получить число ступеней полуполосного ресемплинга.
- [`audio\dsp\msresamp2_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L47615) — Получить коэффициент многоступенчатого полуполосного ресемплинга.
- [`audio\dsp\msresamp2_rrrf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L47616) — Получить тип ресемплинга: `LIQUID_RESAMP_DECIM` или `LIQUID_RESAMP_INTERP`.
- [`audio\dsp\msresamp2_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L47617) — Вывести внутренние данные многоступенчатого ресемплера в `stdout`.
- [`audio\dsp\msresamp2_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47618) — Сбросить внутреннее состояние многоступенчатого ресемплера.
- [`audio\dsp\msresamp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47619) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\msresamp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L47620) — Создать многоступенчатый ресемплер произвольного отношения частот.
- [`audio\dsp\msresamp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47621) — Удалить многоступенчатый ресемплер произвольного отношения частот.
- [`audio\dsp\msresamp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47622) — Применить многоступенчатый ресемплер к одному или нескольким отсчётам.
- [`audio\dsp\msresamp_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L47623) — Получить задержку фильтра в выходных отсчётах.
- [`audio\dsp\msresamp_cccf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L47624) — Получить число выходных отсчётов по текущему состоянию и размеру входного буфера.
- [`audio\dsp\msresamp_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L47625) — Получить общее отношение частот ресемплинга.
- [`audio\dsp\msresamp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L47626) — Вывести внутренние данные многоступенчатого ресемплера в `stdout`.
- [`audio\dsp\msresamp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47627) — Сбросить внутреннее состояние многоступенчатого ресемплера.
- [`audio\dsp\msresamp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47628) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\msresamp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L47629) — Создать многоступенчатый ресемплер произвольного отношения частот.
- [`audio\dsp\msresamp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47630) — Удалить многоступенчатый ресемплер произвольного отношения частот.
- [`audio\dsp\msresamp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47631) — Применить многоступенчатый ресемплер к одному или нескольким отсчётам.
- [`audio\dsp\msresamp_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L47632) — Получить задержку фильтра в выходных отсчётах.
- [`audio\dsp\msresamp_crcf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L47633) — Получить число выходных отсчётов по текущему состоянию и размеру входного буфера.
- [`audio\dsp\msresamp_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L47634) — Получить общее отношение частот ресемплинга.
- [`audio\dsp\msresamp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L47635) — Вывести внутренние данные многоступенчатого ресемплера в `stdout`.
- [`audio\dsp\msresamp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47636) — Сбросить внутреннее состояние многоступенчатого ресемплера.
- [`audio\dsp\msresamp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47637) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\msresamp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L47638) — Создать многоступенчатый ресемплер произвольного отношения частот.
- [`audio\dsp\msresamp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47639) — Удалить многоступенчатый ресемплер произвольного отношения частот.
- [`audio\dsp\msresamp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47640) — Применить многоступенчатый ресемплер к одному или нескольким отсчётам.
- [`audio\dsp\msresamp_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L47641) — Получить задержку фильтра в выходных отсчётах.
- [`audio\dsp\msresamp_rrrf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L47642) — Получить число выходных отсчётов по текущему состоянию и размеру входного буфера.
- [`audio\dsp\msresamp_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L47643) — Получить общее отношение частот ресемплинга.
- [`audio\dsp\msresamp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L47644) — Вывести внутренние данные многоступенчатого ресемплера в `stdout`.
- [`audio\dsp\msresamp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47645) — Сбросить внутреннее состояние многоступенчатого ресемплера.


<a id="family-dsp-polynomial"></a>
### Полиномы

| Аргументы | Назначение и использование |
| --- | --- |
| `_x`, `_y`, `_n` | Координаты и значения `_n` известных точек интерполяции. |
| `_x0` | Координата, в которой вычисляется интерполированное значение. |

- [`audio\dsp\poly_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L47766) — Выполнить интерполяцию Lagrange без промежуточного вычисления коэффициентов.
- [`audio\dsp\polyc_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L47780) — Выполнить интерполяцию Lagrange без промежуточного вычисления коэффициентов.
- [`audio\dsp\polycf_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L47794) — Выполнить интерполяцию Lagrange без промежуточного вычисления коэффициентов.
- [`audio\dsp\polyf_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L47808) — Выполнить интерполяцию Lagrange без промежуточного вычисления коэффициентов.


<a id="family-dsp-resamp2"></a>
### Изменение частоты в два раза

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y` | Децимация читает два отсчёта и записывает один; интерполяция читает один и записывает два. |
| `_m`, `_f0`, `_as` | Полудлина фильтра, нормированная центральная частота и подавление в dB. |
| `_scale` | Множитель выходных отсчётов: значение для `set_scale`, место для результата `get_scale`. |

- [`audio\dsp\resamp2_cccf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L47962) — Применить полуполосный банк анализа к двум последовательным временным отсчётам.
- [`audio\dsp\resamp2_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47963) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\resamp2_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L47964) — Создать полуполосный ресемплер по прототипу фильтра.
- [`audio\dsp\resamp2_cccf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L47965) — Выполнить полуполосную децимацию пары последовательных временных отсчётов.
- [`audio\dsp\resamp2_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47966) — Удалить ресемплер и освободить всю внутреннюю память.
- [`audio\dsp\resamp2_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L47968) — Получить задержку фильтра ресемплера — полудлину `m`.
- [`audio\dsp\resamp2_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L47969)
- [`audio\dsp\resamp2_cccf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L47970) — Выполнить полуполосную интерполяцию одного отсчёта.
- [`audio\dsp\resamp2_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L47971) — Вывести внутренние данные ресемплера в `stdout`.
- [`audio\dsp\resamp2_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L47972) — Пересоздать полуполосный ресемплер с новыми свойствами.
- [`audio\dsp\resamp2_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47973)
- [`audio\dsp\resamp2_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L47974)
- [`audio\dsp\resamp2_cccf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L47975) — Применить полуполосный банк синтеза к паре входных отсчётов.
- [`audio\dsp\resamp2_crcf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L47976) — Применить полуполосный банк анализа к двум последовательным временным отсчётам.
- [`audio\dsp\resamp2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47977) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\resamp2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L47978) — Создать полуполосный ресемплер по прототипу фильтра.
- [`audio\dsp\resamp2_crcf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L47979) — Выполнить полуполосную децимацию пары последовательных временных отсчётов.
- [`audio\dsp\resamp2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47980) — Удалить ресемплер и освободить всю внутреннюю память.
- [`audio\dsp\resamp2_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L47982) — Получить задержку фильтра ресемплера — полудлину `m`.
- [`audio\dsp\resamp2_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L47983)
- [`audio\dsp\resamp2_crcf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L47984) — Выполнить полуполосную интерполяцию одного отсчёта.
- [`audio\dsp\resamp2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L47985) — Вывести внутренние данные ресемплера в `stdout`.
- [`audio\dsp\resamp2_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L47986) — Пересоздать полуполосный ресемплер с новыми свойствами.
- [`audio\dsp\resamp2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47987)
- [`audio\dsp\resamp2_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L47988)
- [`audio\dsp\resamp2_crcf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L47989) — Применить полуполосный банк синтеза к паре входных отсчётов.
- [`audio\dsp\resamp2_rrrf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L47990) — Применить полуполосный банк анализа к двум последовательным временным отсчётам.
- [`audio\dsp\resamp2_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47991) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\resamp2_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L47992) — Создать полуполосный ресемплер по прототипу фильтра.
- [`audio\dsp\resamp2_rrrf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L47993) — Выполнить полуполосную децимацию пары последовательных временных отсчётов.
- [`audio\dsp\resamp2_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47994) — Удалить ресемплер и освободить всю внутреннюю память.
- [`audio\dsp\resamp2_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L47996) — Получить задержку фильтра ресемплера — полудлину `m`.
- [`audio\dsp\resamp2_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L47997)
- [`audio\dsp\resamp2_rrrf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L47998) — Выполнить полуполосную интерполяцию одного отсчёта.
- [`audio\dsp\resamp2_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L47999) — Вывести внутренние данные ресемплера в `stdout`.
- [`audio\dsp\resamp2_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L48000) — Пересоздать полуполосный ресемплер с новыми свойствами.
- [`audio\dsp\resamp2_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L48001)
- [`audio\dsp\resamp2_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L48002)
- [`audio\dsp\resamp2_rrrf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L48003) — Применить полуполосный банк синтеза к паре входных отсчётов.


<a id="family-dsp-resamp"></a>
### Произвольное отношение частот

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_rate`, `_gamma` | Отношение выходной частоты к входной; `_gamma` меняет его множителем. |
| `_x`, `_nx`, `_y`, `_ny`, `_num_written` | Один входной отсчёт либо блок из `_nx`; выходной буфер и фактически записанное число. |
| `_num_input` | Число входных отсчётов для предварительного расчёта размера выхода. |
| `_m`, `_npfb`, `_tau`, `_delta` | Полудлина фильтра, число фаз банка, текущее временное смещение `_tau` и его изменение `_delta` в отсчётах. |
| `_fc`, `_as` | Частота/полоса нормированы к частоте дискретизации; подавление `_as`/`_As` и неравномерность `_ap` задаются в dB. |
| `_scale` | Множитель выходных отсчётов: значение для `set_scale`, место для результата `get_scale`. |

- [`audio\dsp\resamp_cccf_adjust_rate`](../../docs/core_catalog/bindings/audio.lm2#L48004) — Скорректировать отношение частот ресемплера.
- [`audio\dsp\resamp_cccf_adjust_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L48005) — Скорректировать временную фазу ресемплинга.
- [`audio\dsp\resamp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L48006) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\resamp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L48007) — Создать ресемплер произвольного отношения частот по прототипу фильтра.
- [`audio\dsp\resamp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L48008) — Создать ресемплер с заданным отношением частот и параметрами по умолчанию.
- [`audio\dsp\resamp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L48009) — Удалить ресемплер произвольного отношения частот и освободить всю внутреннюю память.
- [`audio\dsp\resamp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L48010) — Пересчитать частоту по одному входному отсчёту и записать результат в выходной массив.
- [`audio\dsp\resamp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L48011) — Пересчитать частоту блока входных отсчётов и записать результат в выходной массив.
- [`audio\dsp\resamp_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L48012) — Получить задержку ресемплера — полудлину фильтра `m`.
- [`audio\dsp\resamp_cccf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L48013) — Получить число выходных отсчётов по текущему состоянию и размеру входного буфера.
- [`audio\dsp\resamp_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L48014) — Получить отношение частот ресемплера.
- [`audio\dsp\resamp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L48015) — Получить масштаб выходных данных ресемплера.
- [`audio\dsp\resamp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L48016) — Вывести внутренние данные ресемплера в `stdout`.
- [`audio\dsp\resamp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L48017) — Сбросить внутреннее состояние ресемплера.
- [`audio\dsp\resamp_cccf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L48018) — Задать отношение частот ресемплера.
- [`audio\dsp\resamp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L48019) — Задать масштаб выходных данных ресемплера.
- [`audio\dsp\resamp_cccf_set_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L48020) — Задать временную фазу ресемплинга.
- [`audio\dsp\resamp_crcf_adjust_rate`](../../docs/core_catalog/bindings/audio.lm2#L48021) — Скорректировать отношение частот ресемплера.
- [`audio\dsp\resamp_crcf_adjust_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L48022) — Скорректировать временную фазу ресемплинга.
- [`audio\dsp\resamp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L48023) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\resamp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L48024) — Создать ресемплер произвольного отношения частот по прототипу фильтра.
- [`audio\dsp\resamp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L48025) — Создать ресемплер с заданным отношением частот и параметрами по умолчанию.
- [`audio\dsp\resamp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L48026) — Удалить ресемплер произвольного отношения частот и освободить всю внутреннюю память.
- [`audio\dsp\resamp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L48027) — Пересчитать частоту по одному входному отсчёту и записать результат в выходной массив.
- [`audio\dsp\resamp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L48028) — Пересчитать частоту блока входных отсчётов и записать результат в выходной массив.
- [`audio\dsp\resamp_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L48029) — Получить задержку ресемплера — полудлину фильтра `m`.
- [`audio\dsp\resamp_crcf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L48030) — Получить число выходных отсчётов по текущему состоянию и размеру входного буфера.
- [`audio\dsp\resamp_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L48031) — Получить отношение частот ресемплера.
- [`audio\dsp\resamp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L48032) — Получить масштаб выходных данных ресемплера.
- [`audio\dsp\resamp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L48033) — Вывести внутренние данные ресемплера в `stdout`.
- [`audio\dsp\resamp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L48034) — Сбросить внутреннее состояние ресемплера.
- [`audio\dsp\resamp_crcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L48035) — Задать отношение частот ресемплера.
- [`audio\dsp\resamp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L48036) — Задать масштаб выходных данных ресемплера.
- [`audio\dsp\resamp_crcf_set_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L48037) — Задать временную фазу ресемплинга.
- [`audio\dsp\resamp_rrrf_adjust_rate`](../../docs/core_catalog/bindings/audio.lm2#L48038) — Скорректировать отношение частот ресемплера.
- [`audio\dsp\resamp_rrrf_adjust_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L48039) — Скорректировать временную фазу ресемплинга.
- [`audio\dsp\resamp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L48040) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\resamp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L48041) — Создать ресемплер произвольного отношения частот по прототипу фильтра.
- [`audio\dsp\resamp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L48042) — Создать ресемплер с заданным отношением частот и параметрами по умолчанию.
- [`audio\dsp\resamp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L48043) — Удалить ресемплер произвольного отношения частот и освободить всю внутреннюю память.
- [`audio\dsp\resamp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L48044) — Пересчитать частоту по одному входному отсчёту и записать результат в выходной массив.
- [`audio\dsp\resamp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L48045) — Пересчитать частоту блока входных отсчётов и записать результат в выходной массив.
- [`audio\dsp\resamp_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L48046) — Получить задержку ресемплера — полудлину фильтра `m`.
- [`audio\dsp\resamp_rrrf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L48047) — Получить число выходных отсчётов по текущему состоянию и размеру входного буфера.
- [`audio\dsp\resamp_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L48048) — Получить отношение частот ресемплера.
- [`audio\dsp\resamp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L48049) — Получить масштаб выходных данных ресемплера.
- [`audio\dsp\resamp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L48050) — Вывести внутренние данные ресемплера в `stdout`.
- [`audio\dsp\resamp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L48051) — Сбросить внутреннее состояние ресемплера.
- [`audio\dsp\resamp_rrrf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L48052) — Задать отношение частот ресемплера.
- [`audio\dsp\resamp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L48053) — Задать масштаб выходных данных ресемплера.
- [`audio\dsp\resamp_rrrf_set_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L48054) — Задать временную фазу ресемплинга.


<a id="family-dsp-rresamp"></a>
### Рациональное отношение частот

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_interp`, `_decim` | Целые P и Q: частота выхода/входа равна P/Q. |
| `_x`, `_y`, `_n` | `execute` преобразует Q входных отсчётов в P выходных; `execute_block` повторяет это `_n` раз. |
| `_buf` | Для `write` — входной блок размера `get_decim`, после сокращения общих множителей P и Q. |
| `_h`, `_m` | Коэффициенты и полудлина прототипа; при ручных коэффициентах размер равен `2×_interp×_m`. |
| `_bw`, `_as`, `_beta`, `_type` | Нормированная полоса, подавление в dB, roll-off и тип прототипа. |
| `_scale` | Множитель выходных отсчётов: значение для `set_scale`, место для результата `get_scale`. |

- [`audio\dsp\rresamp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L48055) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\rresamp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L48056) — Создать ресемплер с внешними коэффициентами и точным отношением частот `P/Q = interp/decim`.
- [`audio\dsp\rresamp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L48057) — Создать ресемплер с точным отношением `interp/decim` и параметрами по умолчанию.
- [`audio\dsp\rresamp_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L48058)
- [`audio\dsp\rresamp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L48059)
- [`audio\dsp\rresamp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L48060) — Удалить ресемплер и освободить всю внутреннюю память.
- [`audio\dsp\rresamp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L48061) — Пересчитать частоту блока с рациональным отношением частот и записать результат в выходной массив.
- [`audio\dsp\rresamp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L48062) — Обработать блок отсчётов.
- [`audio\dsp\rresamp_cccf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L48063) — Получить исходный коэффициент интерполяции до сокращения на общий делитель.
- [`audio\dsp\rresamp_cccf_get_Q`](../../docs/core_catalog/bindings/audio.lm2#L48064) — Получить исходный коэффициент децимации `Q` до сокращения на общий делитель.
- [`audio\dsp\rresamp_cccf_get_block_len`](../../docs/core_catalog/bindings/audio.lm2#L48065) — Получить длину блока, определяемую общим делителем исходных коэффициентов интерполяции `P` и децимации `Q`.
- [`audio\dsp\rresamp_cccf_get_decim`](../../docs/core_catalog/bindings/audio.lm2#L48066) — Получить внутренний коэффициент децимации `Q` после сокращения на общий делитель.
- [`audio\dsp\rresamp_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L48067) — Получить задержку ресемплера — полудлину фильтра `m`.
- [`audio\dsp\rresamp_cccf_get_interp`](../../docs/core_catalog/bindings/audio.lm2#L48068) — Получить внутренний коэффициент интерполяции `P` после сокращения на общий делитель.
- [`audio\dsp\rresamp_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L48069) — Получить отношение частот ресемплера `r = P/Q = interp/decim`.
- [`audio\dsp\rresamp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L48070) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\rresamp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L48071) — Вывести внутренние данные ресемплера в `stdout`.
- [`audio\dsp\rresamp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L48072) — Сбросить внутреннее состояние ресемплера.
- [`audio\dsp\rresamp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L48073) — Задать масштаб выходных данных фильтра; по умолчанию `2 w sqrt(P/Q)`.
- [`audio\dsp\rresamp_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L48074) — Записать в буфер `Q` входных отсчётов после сокращения коэффициентов на общий делитель, не вычисляя выход.
- [`audio\dsp\rresamp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L48075) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\rresamp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L48076) — Создать ресемплер с внешними коэффициентами и точным отношением частот `P/Q = interp/decim`.
- [`audio\dsp\rresamp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L48077) — Создать ресемплер с точным отношением `interp/decim` и параметрами по умолчанию.
- [`audio\dsp\rresamp_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L48078)
- [`audio\dsp\rresamp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L48079)
- [`audio\dsp\rresamp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L48080) — Удалить ресемплер и освободить всю внутреннюю память.
- [`audio\dsp\rresamp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L48081) — Пересчитать частоту блока с рациональным отношением частот и записать результат в выходной массив.
- [`audio\dsp\rresamp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L48082) — Обработать блок отсчётов.
- [`audio\dsp\rresamp_crcf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L48083) — Получить исходный коэффициент интерполяции до сокращения на общий делитель.
- [`audio\dsp\rresamp_crcf_get_Q`](../../docs/core_catalog/bindings/audio.lm2#L48084) — Получить исходный коэффициент децимации `Q` до сокращения на общий делитель.
- [`audio\dsp\rresamp_crcf_get_block_len`](../../docs/core_catalog/bindings/audio.lm2#L48085) — Получить длину блока, определяемую общим делителем исходных коэффициентов интерполяции `P` и децимации `Q`.
- [`audio\dsp\rresamp_crcf_get_decim`](../../docs/core_catalog/bindings/audio.lm2#L48086) — Получить внутренний коэффициент децимации `Q` после сокращения на общий делитель.
- [`audio\dsp\rresamp_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L48087) — Получить задержку ресемплера — полудлину фильтра `m`.
- [`audio\dsp\rresamp_crcf_get_interp`](../../docs/core_catalog/bindings/audio.lm2#L48088) — Получить внутренний коэффициент интерполяции `P` после сокращения на общий делитель.
- [`audio\dsp\rresamp_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L48089) — Получить отношение частот ресемплера `r = P/Q = interp/decim`.
- [`audio\dsp\rresamp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L48090) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\rresamp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L48091) — Вывести внутренние данные ресемплера в `stdout`.
- [`audio\dsp\rresamp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L48092) — Сбросить внутреннее состояние ресемплера.
- [`audio\dsp\rresamp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L48093) — Задать масштаб выходных данных фильтра; по умолчанию `2 w sqrt(P/Q)`.
- [`audio\dsp\rresamp_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L48094) — Записать в буфер `Q` входных отсчётов после сокращения коэффициентов на общий делитель, не вычисляя выход.
- [`audio\dsp\rresamp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L48095) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\rresamp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L48096) — Создать ресемплер с внешними коэффициентами и точным отношением частот `P/Q = interp/decim`.
- [`audio\dsp\rresamp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L48097) — Создать ресемплер с точным отношением `interp/decim` и параметрами по умолчанию.
- [`audio\dsp\rresamp_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L48098)
- [`audio\dsp\rresamp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L48099)
- [`audio\dsp\rresamp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L48100) — Удалить ресемплер и освободить всю внутреннюю память.
- [`audio\dsp\rresamp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L48101) — Пересчитать частоту блока с рациональным отношением частот и записать результат в выходной массив.
- [`audio\dsp\rresamp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L48102) — Обработать блок отсчётов.
- [`audio\dsp\rresamp_rrrf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L48103) — Получить исходный коэффициент интерполяции до сокращения на общий делитель.
- [`audio\dsp\rresamp_rrrf_get_Q`](../../docs/core_catalog/bindings/audio.lm2#L48104) — Получить исходный коэффициент децимации `Q` до сокращения на общий делитель.
- [`audio\dsp\rresamp_rrrf_get_block_len`](../../docs/core_catalog/bindings/audio.lm2#L48105) — Получить длину блока, определяемую общим делителем исходных коэффициентов интерполяции `P` и децимации `Q`.
- [`audio\dsp\rresamp_rrrf_get_decim`](../../docs/core_catalog/bindings/audio.lm2#L48106) — Получить внутренний коэффициент децимации `Q` после сокращения на общий делитель.
- [`audio\dsp\rresamp_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L48107) — Получить задержку ресемплера — полудлину фильтра `m`.
- [`audio\dsp\rresamp_rrrf_get_interp`](../../docs/core_catalog/bindings/audio.lm2#L48108) — Получить внутренний коэффициент интерполяции `P` после сокращения на общий делитель.
- [`audio\dsp\rresamp_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L48109) — Получить отношение частот ресемплера `r = P/Q = interp/decim`.
- [`audio\dsp\rresamp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L48110) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\rresamp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L48111) — Вывести внутренние данные ресемплера в `stdout`.
- [`audio\dsp\rresamp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L48112) — Сбросить внутреннее состояние ресемплера.
- [`audio\dsp\rresamp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L48113) — Задать масштаб выходных данных фильтра; по умолчанию `2 w sqrt(P/Q)`.
- [`audio\dsp\rresamp_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L48114) — Записать в буфер `Q` входных отсчётов после сокращения коэффициентов на общий делитель, не вычисляя выход.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
