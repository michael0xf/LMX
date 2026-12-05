# Изменение частоты дискретизации

Изменение частоты дискретизации — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Resampling меняет частоту дискретизации. Интерполяция увеличивает число отсчётов, децимация уменьшает, а рациональный преобразователь использует отношение двух целых чисел. Для произвольного отношения учитывается фактически полученное число выходных отсчётов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-resampling"></a>
## Изменение частоты дискретизации

Изменение частоты дискретизации с интерполяцией и децимацией.


<a id="family-dsp-dds"></a>
### Синтез и перенос частоты DDS

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y` | DDS-decimator принимает `2^num_stages` входных отсчётов и записывает один; interpolator принимает один и записывает `2^num_stages`. |

- [`audio\dsp\dds_cccf_decim_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25090) — Выполнить DDS в режиме децимации.
- [`audio\dsp\dds_cccf_get_delay_decim`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25116) — Получить задержку в отсчётах в режиме децимации.
- [`audio\dsp\dds_cccf_get_delay_interp`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25128) — Получить задержку в отсчётах в режиме интерполяции.
- [`audio\dsp\dds_cccf_interp_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25165) — Выполнить DDS в режиме интерполяции.


<a id="family-dsp-equalizer"></a>
### Адаптивные эквалайзеры

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_k` | Эквалайзер принимает `_k` входных отсчётов, сдвигает историю и записывает один выходной `_y`. |

- [`audio\dsp\eqlms_cccf_decim_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26398) — Применить эквалайзер в режиме децимации.
- [`audio\dsp\eqlms_rrrf_decim_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26691) — Применить эквалайзер в режиме децимации.


<a id="family-dsp-msresamp"></a>
### Многоступенчатое изменение частоты

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_r`, `_type`, `_num_stages` | Отношение output/input либо направление и число каскадов с отношением `2^_num_stages`. |
| `_x`, `_nx`, `_y`, `_ny` | Вход из `_nx` отсчётов, выходной буфер и место для фактически записанного числа `_ny`. |
| `_num_input` | Число будущих входных отсчётов для расчёта требуемой вместимости выхода. |
| `_fc`, `_f0`, `_as` | Частота/полоса нормированы к частоте дискретизации; подавление `_as`/`_As` и неравномерность `_ap` задаются в dB. |

- [`audio\dsp\msresamp2_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42004) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\msresamp2_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42016) — Создать многоступенчатый полуполосный ресемплер в режиме дециматора или интерполятора.
- [`audio\dsp\msresamp2_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42032) — Удалить многоступенчатый полуполосный ресемплер и освободить всю внутреннюю память.
- [`audio\dsp\msresamp2_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42044) — Выполнить многоступенчатый ресемплинг с коэффициентом `M = 2^num_stages`.
- [`audio\dsp\msresamp2_cccf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42058) — Получить групповую задержку в выходных отсчётах.
- [`audio\dsp\msresamp2_cccf_get_num_stages`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42070) — Получить число ступеней полуполосного ресемплинга.
- [`audio\dsp\msresamp2_cccf_get_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42082) — Получить коэффициент многоступенчатого полуполосного ресемплинга.
- [`audio\dsp\msresamp2_cccf_get_type`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42094) — Получить тип ресемплинга: `LIQUID_RESAMP_DECIM` или `LIQUID_RESAMP_INTERP`.
- [`audio\dsp\msresamp2_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42106) — Вывести внутренние данные многоступенчатого ресемплера в `stdout`.
- [`audio\dsp\msresamp2_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42118) — Сбросить внутреннее состояние многоступенчатого ресемплера.
- [`audio\dsp\msresamp2_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42130) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\msresamp2_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42142) — Создать многоступенчатый полуполосный ресемплер в режиме дециматора или интерполятора.
- [`audio\dsp\msresamp2_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42158) — Удалить многоступенчатый полуполосный ресемплер и освободить всю внутреннюю память.
- [`audio\dsp\msresamp2_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42170) — Выполнить многоступенчатый ресемплинг с коэффициентом `M = 2^num_stages`.
- [`audio\dsp\msresamp2_crcf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42184) — Получить групповую задержку в выходных отсчётах.
- [`audio\dsp\msresamp2_crcf_get_num_stages`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42196) — Получить число ступеней полуполосного ресемплинга.
- [`audio\dsp\msresamp2_crcf_get_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42208) — Получить коэффициент многоступенчатого полуполосного ресемплинга.
- [`audio\dsp\msresamp2_crcf_get_type`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42220) — Получить тип ресемплинга: `LIQUID_RESAMP_DECIM` или `LIQUID_RESAMP_INTERP`.
- [`audio\dsp\msresamp2_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42232) — Вывести внутренние данные многоступенчатого ресемплера в `stdout`.
- [`audio\dsp\msresamp2_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42244) — Сбросить внутреннее состояние многоступенчатого ресемплера.
- [`audio\dsp\msresamp2_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42256) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\msresamp2_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42268) — Создать многоступенчатый полуполосный ресемплер в режиме дециматора или интерполятора.
- [`audio\dsp\msresamp2_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42284) — Удалить многоступенчатый полуполосный ресемплер и освободить всю внутреннюю память.
- [`audio\dsp\msresamp2_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42296) — Выполнить многоступенчатый ресемплинг с коэффициентом `M = 2^num_stages`.
- [`audio\dsp\msresamp2_rrrf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42310) — Получить групповую задержку в выходных отсчётах.
- [`audio\dsp\msresamp2_rrrf_get_num_stages`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42322) — Получить число ступеней полуполосного ресемплинга.
- [`audio\dsp\msresamp2_rrrf_get_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42334) — Получить коэффициент многоступенчатого полуполосного ресемплинга.
- [`audio\dsp\msresamp2_rrrf_get_type`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42346) — Получить тип ресемплинга: `LIQUID_RESAMP_DECIM` или `LIQUID_RESAMP_INTERP`.
- [`audio\dsp\msresamp2_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42358) — Вывести внутренние данные многоступенчатого ресемплера в `stdout`.
- [`audio\dsp\msresamp2_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42370) — Сбросить внутреннее состояние многоступенчатого ресемплера.
- [`audio\dsp\msresamp_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42382) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\msresamp_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42394) — Создать многоступенчатый ресемплер произвольного отношения частот.
- [`audio\dsp\msresamp_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42407) — Удалить многоступенчатый ресемплер произвольного отношения частот.
- [`audio\dsp\msresamp_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42419) — Применить многоступенчатый ресемплер к одному или нескольким отсчётам.
- [`audio\dsp\msresamp_cccf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42435) — Получить задержку фильтра в выходных отсчётах.
- [`audio\dsp\msresamp_cccf_get_num_output`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42447) — Получить число выходных отсчётов по текущему состоянию и размеру входного буфера.
- [`audio\dsp\msresamp_cccf_get_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42460) — Получить общее отношение частот ресемплинга.
- [`audio\dsp\msresamp_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42472) — Вывести внутренние данные многоступенчатого ресемплера в `stdout`.
- [`audio\dsp\msresamp_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42484) — Сбросить внутреннее состояние многоступенчатого ресемплера.
- [`audio\dsp\msresamp_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42496) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\msresamp_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42508) — Создать многоступенчатый ресемплер произвольного отношения частот.
- [`audio\dsp\msresamp_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42521) — Удалить многоступенчатый ресемплер произвольного отношения частот.
- [`audio\dsp\msresamp_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42533) — Применить многоступенчатый ресемплер к одному или нескольким отсчётам.
- [`audio\dsp\msresamp_crcf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42549) — Получить задержку фильтра в выходных отсчётах.
- [`audio\dsp\msresamp_crcf_get_num_output`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42561) — Получить число выходных отсчётов по текущему состоянию и размеру входного буфера.
- [`audio\dsp\msresamp_crcf_get_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42574) — Получить общее отношение частот ресемплинга.
- [`audio\dsp\msresamp_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42586) — Вывести внутренние данные многоступенчатого ресемплера в `stdout`.
- [`audio\dsp\msresamp_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42598) — Сбросить внутреннее состояние многоступенчатого ресемплера.
- [`audio\dsp\msresamp_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42610) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\msresamp_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42622) — Создать многоступенчатый ресемплер произвольного отношения частот.
- [`audio\dsp\msresamp_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42635) — Удалить многоступенчатый ресемплер произвольного отношения частот.
- [`audio\dsp\msresamp_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42647) — Применить многоступенчатый ресемплер к одному или нескольким отсчётам.
- [`audio\dsp\msresamp_rrrf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42663) — Получить задержку фильтра в выходных отсчётах.
- [`audio\dsp\msresamp_rrrf_get_num_output`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42675) — Получить число выходных отсчётов по текущему состоянию и размеру входного буфера.
- [`audio\dsp\msresamp_rrrf_get_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42688) — Получить общее отношение частот ресемплинга.
- [`audio\dsp\msresamp_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42700) — Вывести внутренние данные многоступенчатого ресемплера в `stdout`.
- [`audio\dsp\msresamp_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42712) — Сбросить внутреннее состояние многоступенчатого ресемплера.


<a id="family-dsp-polynomial"></a>
### Полиномы

| Аргументы | Назначение и использование |
| --- | --- |
| `_x`, `_y`, `_n` | Координаты и значения `_n` известных точек интерполяции. |
| `_x0` | Координата, в которой вычисляется интерполированное значение. |

- [`audio\dsp\poly_interp_lagrange`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44299) — Выполнить интерполяцию Lagrange без промежуточного вычисления коэффициентов.
- [`audio\dsp\polyc_interp_lagrange`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44503) — Выполнить интерполяцию Lagrange без промежуточного вычисления коэффициентов.
- [`audio\dsp\polycf_interp_lagrange`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44707) — Выполнить интерполяцию Lagrange без промежуточного вычисления коэффициентов.
- [`audio\dsp\polyf_interp_lagrange`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44911) — Выполнить интерполяцию Lagrange без промежуточного вычисления коэффициентов.


<a id="family-dsp-resamp2"></a>
### Изменение частоты в два раза

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y` | Децимация читает два отсчёта и записывает один; интерполяция читает один и записывает два. |
| `_m`, `_f0`, `_as` | Полудлина фильтра, нормированная центральная частота и подавление в dB. |
| `_scale` | Множитель выходных отсчётов: значение для `set_scale`, место для результата `get_scale`. |

- [`audio\dsp\resamp2_cccf_analyzer_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46912) — Применить полуполосный банк анализа к двум последовательным временным отсчётам.
- [`audio\dsp\resamp2_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46926) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\resamp2_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46938) — Создать полуполосный ресемплер по прототипу фильтра.
- [`audio\dsp\resamp2_cccf_decim_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46952) — Выполнить полуполосную децимацию пары последовательных временных отсчётов.
- [`audio\dsp\resamp2_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46966) — Удалить ресемплер и освободить всю внутреннюю память.
- [`audio\dsp\resamp2_cccf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46993) — Получить задержку фильтра ресемплера — полудлину `m`.
- [`audio\dsp\resamp2_cccf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47005)
- [`audio\dsp\resamp2_cccf_interp_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47018) — Выполнить полуполосную интерполяцию одного отсчёта.
- [`audio\dsp\resamp2_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47032) — Вывести внутренние данные ресемплера в `stdout`.
- [`audio\dsp\resamp2_cccf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47044) — Пересоздать полуполосный ресемплер с новыми свойствами.
- [`audio\dsp\resamp2_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47059)
- [`audio\dsp\resamp2_cccf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47071)
- [`audio\dsp\resamp2_cccf_synthesizer_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47084) — Применить полуполосный банк синтеза к паре входных отсчётов.
- [`audio\dsp\resamp2_crcf_analyzer_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47098) — Применить полуполосный банк анализа к двум последовательным временным отсчётам.
- [`audio\dsp\resamp2_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47112) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\resamp2_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47124) — Создать полуполосный ресемплер по прототипу фильтра.
- [`audio\dsp\resamp2_crcf_decim_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47138) — Выполнить полуполосную децимацию пары последовательных временных отсчётов.
- [`audio\dsp\resamp2_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47152) — Удалить ресемплер и освободить всю внутреннюю память.
- [`audio\dsp\resamp2_crcf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47179) — Получить задержку фильтра ресемплера — полудлину `m`.
- [`audio\dsp\resamp2_crcf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47191)
- [`audio\dsp\resamp2_crcf_interp_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47204) — Выполнить полуполосную интерполяцию одного отсчёта.
- [`audio\dsp\resamp2_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47218) — Вывести внутренние данные ресемплера в `stdout`.
- [`audio\dsp\resamp2_crcf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47230) — Пересоздать полуполосный ресемплер с новыми свойствами.
- [`audio\dsp\resamp2_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47245)
- [`audio\dsp\resamp2_crcf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47257)
- [`audio\dsp\resamp2_crcf_synthesizer_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47270) — Применить полуполосный банк синтеза к паре входных отсчётов.
- [`audio\dsp\resamp2_rrrf_analyzer_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47284) — Применить полуполосный банк анализа к двум последовательным временным отсчётам.
- [`audio\dsp\resamp2_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47298) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\resamp2_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47310) — Создать полуполосный ресемплер по прототипу фильтра.
- [`audio\dsp\resamp2_rrrf_decim_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47324) — Выполнить полуполосную децимацию пары последовательных временных отсчётов.
- [`audio\dsp\resamp2_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47338) — Удалить ресемплер и освободить всю внутреннюю память.
- [`audio\dsp\resamp2_rrrf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47365) — Получить задержку фильтра ресемплера — полудлину `m`.
- [`audio\dsp\resamp2_rrrf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47377)
- [`audio\dsp\resamp2_rrrf_interp_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47390) — Выполнить полуполосную интерполяцию одного отсчёта.
- [`audio\dsp\resamp2_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47404) — Вывести внутренние данные ресемплера в `stdout`.
- [`audio\dsp\resamp2_rrrf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47416) — Пересоздать полуполосный ресемплер с новыми свойствами.
- [`audio\dsp\resamp2_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47431)
- [`audio\dsp\resamp2_rrrf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47443)
- [`audio\dsp\resamp2_rrrf_synthesizer_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47456) — Применить полуполосный банк синтеза к паре входных отсчётов.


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

- [`audio\dsp\resamp_cccf_adjust_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47470) — Скорректировать отношение частот ресемплера.
- [`audio\dsp\resamp_cccf_adjust_timing_phase`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47483) — Скорректировать временную фазу ресемплинга.
- [`audio\dsp\resamp_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47496) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\resamp_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47508) — Создать ресемплер произвольного отношения частот по прототипу фильтра.
- [`audio\dsp\resamp_cccf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47524) — Создать ресемплер с заданным отношением частот и параметрами по умолчанию.
- [`audio\dsp\resamp_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47536) — Удалить ресемплер произвольного отношения частот и освободить всю внутреннюю память.
- [`audio\dsp\resamp_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47548) — Пересчитать частоту по одному входному отсчёту и записать результат в выходной массив.
- [`audio\dsp\resamp_cccf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47563) — Пересчитать частоту блока входных отсчётов и записать результат в выходной массив.
- [`audio\dsp\resamp_cccf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47579) — Получить задержку ресемплера — полудлину фильтра `m`.
- [`audio\dsp\resamp_cccf_get_num_output`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47591) — Получить число выходных отсчётов по текущему состоянию и размеру входного буфера.
- [`audio\dsp\resamp_cccf_get_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47604) — Получить отношение частот ресемплера.
- [`audio\dsp\resamp_cccf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47616) — Получить масштаб выходных данных ресемплера.
- [`audio\dsp\resamp_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47629) — Вывести внутренние данные ресемплера в `stdout`.
- [`audio\dsp\resamp_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47641) — Сбросить внутреннее состояние ресемплера.
- [`audio\dsp\resamp_cccf_set_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47653) — Задать отношение частот ресемплера.
- [`audio\dsp\resamp_cccf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47666) — Задать масштаб выходных данных ресемплера.
- [`audio\dsp\resamp_cccf_set_timing_phase`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47679) — Задать временную фазу ресемплинга.
- [`audio\dsp\resamp_crcf_adjust_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47692) — Скорректировать отношение частот ресемплера.
- [`audio\dsp\resamp_crcf_adjust_timing_phase`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47705) — Скорректировать временную фазу ресемплинга.
- [`audio\dsp\resamp_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47718) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\resamp_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47730) — Создать ресемплер произвольного отношения частот по прототипу фильтра.
- [`audio\dsp\resamp_crcf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47746) — Создать ресемплер с заданным отношением частот и параметрами по умолчанию.
- [`audio\dsp\resamp_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47758) — Удалить ресемплер произвольного отношения частот и освободить всю внутреннюю память.
- [`audio\dsp\resamp_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47770) — Пересчитать частоту по одному входному отсчёту и записать результат в выходной массив.
- [`audio\dsp\resamp_crcf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47785) — Пересчитать частоту блока входных отсчётов и записать результат в выходной массив.
- [`audio\dsp\resamp_crcf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47801) — Получить задержку ресемплера — полудлину фильтра `m`.
- [`audio\dsp\resamp_crcf_get_num_output`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47813) — Получить число выходных отсчётов по текущему состоянию и размеру входного буфера.
- [`audio\dsp\resamp_crcf_get_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47826) — Получить отношение частот ресемплера.
- [`audio\dsp\resamp_crcf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47838) — Получить масштаб выходных данных ресемплера.
- [`audio\dsp\resamp_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47851) — Вывести внутренние данные ресемплера в `stdout`.
- [`audio\dsp\resamp_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47863) — Сбросить внутреннее состояние ресемплера.
- [`audio\dsp\resamp_crcf_set_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47875) — Задать отношение частот ресемплера.
- [`audio\dsp\resamp_crcf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47888) — Задать масштаб выходных данных ресемплера.
- [`audio\dsp\resamp_crcf_set_timing_phase`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47901) — Задать временную фазу ресемплинга.
- [`audio\dsp\resamp_rrrf_adjust_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47914) — Скорректировать отношение частот ресемплера.
- [`audio\dsp\resamp_rrrf_adjust_timing_phase`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47927) — Скорректировать временную фазу ресемплинга.
- [`audio\dsp\resamp_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47940) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\resamp_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47952) — Создать ресемплер произвольного отношения частот по прототипу фильтра.
- [`audio\dsp\resamp_rrrf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47968) — Создать ресемплер с заданным отношением частот и параметрами по умолчанию.
- [`audio\dsp\resamp_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47980) — Удалить ресемплер произвольного отношения частот и освободить всю внутреннюю память.
- [`audio\dsp\resamp_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47992) — Пересчитать частоту по одному входному отсчёту и записать результат в выходной массив.
- [`audio\dsp\resamp_rrrf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48007) — Пересчитать частоту блока входных отсчётов и записать результат в выходной массив.
- [`audio\dsp\resamp_rrrf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48023) — Получить задержку ресемплера — полудлину фильтра `m`.
- [`audio\dsp\resamp_rrrf_get_num_output`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48035) — Получить число выходных отсчётов по текущему состоянию и размеру входного буфера.
- [`audio\dsp\resamp_rrrf_get_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48048) — Получить отношение частот ресемплера.
- [`audio\dsp\resamp_rrrf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48060) — Получить масштаб выходных данных ресемплера.
- [`audio\dsp\resamp_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48073) — Вывести внутренние данные ресемплера в `stdout`.
- [`audio\dsp\resamp_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48085) — Сбросить внутреннее состояние ресемплера.
- [`audio\dsp\resamp_rrrf_set_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48097) — Задать отношение частот ресемплера.
- [`audio\dsp\resamp_rrrf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48110) — Задать масштаб выходных данных ресемплера.
- [`audio\dsp\resamp_rrrf_set_timing_phase`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48123) — Задать временную фазу ресемплинга.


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

- [`audio\dsp\rresamp_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48136) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\rresamp_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48148) — Создать ресемплер с внешними коэффициентами и точным отношением частот `P/Q = interp/decim`.
- [`audio\dsp\rresamp_cccf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48163) — Создать ресемплер с точным отношением `interp/decim` и параметрами по умолчанию.
- [`audio\dsp\rresamp_cccf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48176)
- [`audio\dsp\rresamp_cccf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48192)
- [`audio\dsp\rresamp_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48208) — Удалить ресемплер и освободить всю внутреннюю память.
- [`audio\dsp\rresamp_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48220) — Пересчитать частоту блока с рациональным отношением частот и записать результат в выходной массив.
- [`audio\dsp\rresamp_cccf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48234) — Обработать блок отсчётов.
- [`audio\dsp\rresamp_cccf_get_P`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48249) — Получить исходный коэффициент интерполяции до сокращения на общий делитель.
- [`audio\dsp\rresamp_cccf_get_Q`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48261) — Получить исходный коэффициент децимации `Q` до сокращения на общий делитель.
- [`audio\dsp\rresamp_cccf_get_block_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48273) — Получить длину блока, определяемую общим делителем исходных коэффициентов интерполяции `P` и децимации `Q`.
- [`audio\dsp\rresamp_cccf_get_decim`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48285) — Получить внутренний коэффициент децимации `Q` после сокращения на общий делитель.
- [`audio\dsp\rresamp_cccf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48297) — Получить задержку ресемплера — полудлину фильтра `m`.
- [`audio\dsp\rresamp_cccf_get_interp`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48309) — Получить внутренний коэффициент интерполяции `P` после сокращения на общий делитель.
- [`audio\dsp\rresamp_cccf_get_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48321) — Получить отношение частот ресемплера `r = P/Q = interp/decim`.
- [`audio\dsp\rresamp_cccf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48333) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\rresamp_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48346) — Вывести внутренние данные ресемплера в `stdout`.
- [`audio\dsp\rresamp_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48358) — Сбросить внутреннее состояние ресемплера.
- [`audio\dsp\rresamp_cccf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48370) — Задать масштаб выходных данных фильтра; по умолчанию `2 w sqrt(P/Q)`.
- [`audio\dsp\rresamp_cccf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48383) — Записать в буфер `Q` входных отсчётов после сокращения коэффициентов на общий делитель, не вычисляя выход.
- [`audio\dsp\rresamp_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48396) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\rresamp_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48408) — Создать ресемплер с внешними коэффициентами и точным отношением частот `P/Q = interp/decim`.
- [`audio\dsp\rresamp_crcf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48423) — Создать ресемплер с точным отношением `interp/decim` и параметрами по умолчанию.
- [`audio\dsp\rresamp_crcf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48436)
- [`audio\dsp\rresamp_crcf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48452)
- [`audio\dsp\rresamp_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48468) — Удалить ресемплер и освободить всю внутреннюю память.
- [`audio\dsp\rresamp_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48480) — Пересчитать частоту блока с рациональным отношением частот и записать результат в выходной массив.
- [`audio\dsp\rresamp_crcf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48494) — Обработать блок отсчётов.
- [`audio\dsp\rresamp_crcf_get_P`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48509) — Получить исходный коэффициент интерполяции до сокращения на общий делитель.
- [`audio\dsp\rresamp_crcf_get_Q`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48521) — Получить исходный коэффициент децимации `Q` до сокращения на общий делитель.
- [`audio\dsp\rresamp_crcf_get_block_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48533) — Получить длину блока, определяемую общим делителем исходных коэффициентов интерполяции `P` и децимации `Q`.
- [`audio\dsp\rresamp_crcf_get_decim`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48545) — Получить внутренний коэффициент децимации `Q` после сокращения на общий делитель.
- [`audio\dsp\rresamp_crcf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48557) — Получить задержку ресемплера — полудлину фильтра `m`.
- [`audio\dsp\rresamp_crcf_get_interp`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48569) — Получить внутренний коэффициент интерполяции `P` после сокращения на общий делитель.
- [`audio\dsp\rresamp_crcf_get_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48581) — Получить отношение частот ресемплера `r = P/Q = interp/decim`.
- [`audio\dsp\rresamp_crcf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48593) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\rresamp_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48606) — Вывести внутренние данные ресемплера в `stdout`.
- [`audio\dsp\rresamp_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48618) — Сбросить внутреннее состояние ресемплера.
- [`audio\dsp\rresamp_crcf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48630) — Задать масштаб выходных данных фильтра; по умолчанию `2 w sqrt(P/Q)`.
- [`audio\dsp\rresamp_crcf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48643) — Записать в буфер `Q` входных отсчётов после сокращения коэффициентов на общий делитель, не вычисляя выход.
- [`audio\dsp\rresamp_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48656) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\rresamp_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48668) — Создать ресемплер с внешними коэффициентами и точным отношением частот `P/Q = interp/decim`.
- [`audio\dsp\rresamp_rrrf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48683) — Создать ресемплер с точным отношением `interp/decim` и параметрами по умолчанию.
- [`audio\dsp\rresamp_rrrf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48696)
- [`audio\dsp\rresamp_rrrf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48712)
- [`audio\dsp\rresamp_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48728) — Удалить ресемплер и освободить всю внутреннюю память.
- [`audio\dsp\rresamp_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48740) — Пересчитать частоту блока с рациональным отношением частот и записать результат в выходной массив.
- [`audio\dsp\rresamp_rrrf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48754) — Обработать блок отсчётов.
- [`audio\dsp\rresamp_rrrf_get_P`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48769) — Получить исходный коэффициент интерполяции до сокращения на общий делитель.
- [`audio\dsp\rresamp_rrrf_get_Q`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48781) — Получить исходный коэффициент децимации `Q` до сокращения на общий делитель.
- [`audio\dsp\rresamp_rrrf_get_block_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48793) — Получить длину блока, определяемую общим делителем исходных коэффициентов интерполяции `P` и децимации `Q`.
- [`audio\dsp\rresamp_rrrf_get_decim`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48805) — Получить внутренний коэффициент децимации `Q` после сокращения на общий делитель.
- [`audio\dsp\rresamp_rrrf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48817) — Получить задержку ресемплера — полудлину фильтра `m`.
- [`audio\dsp\rresamp_rrrf_get_interp`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48829) — Получить внутренний коэффициент интерполяции `P` после сокращения на общий делитель.
- [`audio\dsp\rresamp_rrrf_get_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48841) — Получить отношение частот ресемплера `r = P/Q = interp/decim`.
- [`audio\dsp\rresamp_rrrf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48853) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\rresamp_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48866) — Вывести внутренние данные ресемплера в `stdout`.
- [`audio\dsp\rresamp_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48878) — Сбросить внутреннее состояние ресемплера.
- [`audio\dsp\rresamp_rrrf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48890) — Задать масштаб выходных данных фильтра; по умолчанию `2 w sqrt(P/Q)`.
- [`audio\dsp\rresamp_rrrf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48903) — Записать в буфер `Q` входных отсчётов после сокращения коэффициентов на общий делитель, не вычисляя выход.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
