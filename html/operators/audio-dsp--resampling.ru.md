# Изменение частоты дискретизации

Изменение частоты дискретизации — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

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

- `audio\dsp\dds_cccf_decim_execute` — Выполнить DDS в режиме децимации.
- `audio\dsp\dds_cccf_get_delay_decim` — Получить задержку в отсчётах в режиме децимации.
- `audio\dsp\dds_cccf_get_delay_interp` — Получить задержку в отсчётах в режиме интерполяции.
- `audio\dsp\dds_cccf_interp_execute` — Выполнить DDS в режиме интерполяции.


<a id="family-dsp-equalizer"></a>
### Адаптивные эквалайзеры

- `audio\dsp\eqlms_cccf_decim_execute` — Применить эквалайзер в режиме децимации.
- `audio\dsp\eqlms_rrrf_decim_execute` — Применить эквалайзер в режиме децимации.


<a id="family-dsp-msresamp"></a>
### Многоступенчатое изменение частоты

- `audio\dsp\msresamp2_cccf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\msresamp2_cccf_create` — Создать многоступенчатый полуполосный ресемплер в режиме дециматора или интерполятора.
- `audio\dsp\msresamp2_cccf_destroy` — Удалить многоступенчатый полуполосный ресемплер и освободить всю внутреннюю память.
- `audio\dsp\msresamp2_cccf_execute` — Выполнить многоступенчатый ресемплинг с коэффициентом `M = 2^num_stages`.
- `audio\dsp\msresamp2_cccf_get_delay` — Получить групповую задержку в выходных отсчётах.
- `audio\dsp\msresamp2_cccf_get_num_stages` — Получить число ступеней полуполосного ресемплинга.
- `audio\dsp\msresamp2_cccf_get_rate` — Получить коэффициент многоступенчатого полуполосного ресемплинга.
- `audio\dsp\msresamp2_cccf_get_type` — Получить тип ресемплинга: `LIQUID_RESAMP_DECIM` или `LIQUID_RESAMP_INTERP`.
- `audio\dsp\msresamp2_cccf_print` — Вывести внутренние данные многоступенчатого ресемплера в `stdout`.
- `audio\dsp\msresamp2_cccf_reset` — Сбросить внутреннее состояние многоступенчатого ресемплера.
- `audio\dsp\msresamp2_crcf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\msresamp2_crcf_create` — Создать многоступенчатый полуполосный ресемплер в режиме дециматора или интерполятора.
- `audio\dsp\msresamp2_crcf_destroy` — Удалить многоступенчатый полуполосный ресемплер и освободить всю внутреннюю память.
- `audio\dsp\msresamp2_crcf_execute` — Выполнить многоступенчатый ресемплинг с коэффициентом `M = 2^num_stages`.
- `audio\dsp\msresamp2_crcf_get_delay` — Получить групповую задержку в выходных отсчётах.
- `audio\dsp\msresamp2_crcf_get_num_stages` — Получить число ступеней полуполосного ресемплинга.
- `audio\dsp\msresamp2_crcf_get_rate` — Получить коэффициент многоступенчатого полуполосного ресемплинга.
- `audio\dsp\msresamp2_crcf_get_type` — Получить тип ресемплинга: `LIQUID_RESAMP_DECIM` или `LIQUID_RESAMP_INTERP`.
- `audio\dsp\msresamp2_crcf_print` — Вывести внутренние данные многоступенчатого ресемплера в `stdout`.
- `audio\dsp\msresamp2_crcf_reset` — Сбросить внутреннее состояние многоступенчатого ресемплера.
- `audio\dsp\msresamp2_rrrf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\msresamp2_rrrf_create` — Создать многоступенчатый полуполосный ресемплер в режиме дециматора или интерполятора.
- `audio\dsp\msresamp2_rrrf_destroy` — Удалить многоступенчатый полуполосный ресемплер и освободить всю внутреннюю память.
- `audio\dsp\msresamp2_rrrf_execute` — Выполнить многоступенчатый ресемплинг с коэффициентом `M = 2^num_stages`.
- `audio\dsp\msresamp2_rrrf_get_delay` — Получить групповую задержку в выходных отсчётах.
- `audio\dsp\msresamp2_rrrf_get_num_stages` — Получить число ступеней полуполосного ресемплинга.
- `audio\dsp\msresamp2_rrrf_get_rate` — Получить коэффициент многоступенчатого полуполосного ресемплинга.
- `audio\dsp\msresamp2_rrrf_get_type` — Получить тип ресемплинга: `LIQUID_RESAMP_DECIM` или `LIQUID_RESAMP_INTERP`.
- `audio\dsp\msresamp2_rrrf_print` — Вывести внутренние данные многоступенчатого ресемплера в `stdout`.
- `audio\dsp\msresamp2_rrrf_reset` — Сбросить внутреннее состояние многоступенчатого ресемплера.
- `audio\dsp\msresamp_cccf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\msresamp_cccf_create` — Создать многоступенчатый ресемплер произвольного отношения частот.
- `audio\dsp\msresamp_cccf_destroy` — Удалить многоступенчатый ресемплер произвольного отношения частот.
- `audio\dsp\msresamp_cccf_execute` — Применить многоступенчатый ресемплер к одному или нескольким отсчётам.
- `audio\dsp\msresamp_cccf_get_delay` — Получить задержку фильтра в выходных отсчётах.
- `audio\dsp\msresamp_cccf_get_num_output` — Получить число выходных отсчётов по текущему состоянию и размеру входного буфера.
- `audio\dsp\msresamp_cccf_get_rate` — Получить общее отношение частот ресемплинга.
- `audio\dsp\msresamp_cccf_print` — Вывести внутренние данные многоступенчатого ресемплера в `stdout`.
- `audio\dsp\msresamp_cccf_reset` — Сбросить внутреннее состояние многоступенчатого ресемплера.
- `audio\dsp\msresamp_crcf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\msresamp_crcf_create` — Создать многоступенчатый ресемплер произвольного отношения частот.
- `audio\dsp\msresamp_crcf_destroy` — Удалить многоступенчатый ресемплер произвольного отношения частот.
- `audio\dsp\msresamp_crcf_execute` — Применить многоступенчатый ресемплер к одному или нескольким отсчётам.
- `audio\dsp\msresamp_crcf_get_delay` — Получить задержку фильтра в выходных отсчётах.
- `audio\dsp\msresamp_crcf_get_num_output` — Получить число выходных отсчётов по текущему состоянию и размеру входного буфера.
- `audio\dsp\msresamp_crcf_get_rate` — Получить общее отношение частот ресемплинга.
- `audio\dsp\msresamp_crcf_print` — Вывести внутренние данные многоступенчатого ресемплера в `stdout`.
- `audio\dsp\msresamp_crcf_reset` — Сбросить внутреннее состояние многоступенчатого ресемплера.
- `audio\dsp\msresamp_rrrf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\msresamp_rrrf_create` — Создать многоступенчатый ресемплер произвольного отношения частот.
- `audio\dsp\msresamp_rrrf_destroy` — Удалить многоступенчатый ресемплер произвольного отношения частот.
- `audio\dsp\msresamp_rrrf_execute` — Применить многоступенчатый ресемплер к одному или нескольким отсчётам.
- `audio\dsp\msresamp_rrrf_get_delay` — Получить задержку фильтра в выходных отсчётах.
- `audio\dsp\msresamp_rrrf_get_num_output` — Получить число выходных отсчётов по текущему состоянию и размеру входного буфера.
- `audio\dsp\msresamp_rrrf_get_rate` — Получить общее отношение частот ресемплинга.
- `audio\dsp\msresamp_rrrf_print` — Вывести внутренние данные многоступенчатого ресемплера в `stdout`.
- `audio\dsp\msresamp_rrrf_reset` — Сбросить внутреннее состояние многоступенчатого ресемплера.


<a id="family-dsp-polynomial"></a>
### Полиномы

- `audio\dsp\poly_interp_lagrange` — Выполнить интерполяцию Lagrange без промежуточного вычисления коэффициентов.
- `audio\dsp\polyc_interp_lagrange` — Выполнить интерполяцию Lagrange без промежуточного вычисления коэффициентов.
- `audio\dsp\polycf_interp_lagrange` — Выполнить интерполяцию Lagrange без промежуточного вычисления коэффициентов.
- `audio\dsp\polyf_interp_lagrange` — Выполнить интерполяцию Lagrange без промежуточного вычисления коэффициентов.


<a id="family-dsp-resamp2"></a>
### Изменение частоты в два раза

- `audio\dsp\resamp2_cccf_analyzer_execute` — Применить полуполосный банк анализа к двум последовательным временным отсчётам.
- `audio\dsp\resamp2_cccf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\resamp2_cccf_create` — Создать полуполосный ресемплер по прототипу фильтра.
- `audio\dsp\resamp2_cccf_decim_execute` — Выполнить полуполосную децимацию пары последовательных временных отсчётов.
- `audio\dsp\resamp2_cccf_destroy` — Удалить ресемплер и освободить всю внутреннюю память.
- `audio\dsp\resamp2_cccf_get_delay` — Получить задержку фильтра ресемплера — полудлину `m`.
- `audio\dsp\resamp2_cccf_get_scale`
- `audio\dsp\resamp2_cccf_interp_execute` — Выполнить полуполосную интерполяцию одного отсчёта.
- `audio\dsp\resamp2_cccf_print` — Вывести внутренние данные ресемплера в `stdout`.
- `audio\dsp\resamp2_cccf_recreate` — Пересоздать полуполосный ресемплер с новыми свойствами.
- `audio\dsp\resamp2_cccf_reset`
- `audio\dsp\resamp2_cccf_set_scale`
- `audio\dsp\resamp2_cccf_synthesizer_execute` — Применить полуполосный банк синтеза к паре входных отсчётов.
- `audio\dsp\resamp2_crcf_analyzer_execute` — Применить полуполосный банк анализа к двум последовательным временным отсчётам.
- `audio\dsp\resamp2_crcf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\resamp2_crcf_create` — Создать полуполосный ресемплер по прототипу фильтра.
- `audio\dsp\resamp2_crcf_decim_execute` — Выполнить полуполосную децимацию пары последовательных временных отсчётов.
- `audio\dsp\resamp2_crcf_destroy` — Удалить ресемплер и освободить всю внутреннюю память.
- `audio\dsp\resamp2_crcf_get_delay` — Получить задержку фильтра ресемплера — полудлину `m`.
- `audio\dsp\resamp2_crcf_get_scale`
- `audio\dsp\resamp2_crcf_interp_execute` — Выполнить полуполосную интерполяцию одного отсчёта.
- `audio\dsp\resamp2_crcf_print` — Вывести внутренние данные ресемплера в `stdout`.
- `audio\dsp\resamp2_crcf_recreate` — Пересоздать полуполосный ресемплер с новыми свойствами.
- `audio\dsp\resamp2_crcf_reset`
- `audio\dsp\resamp2_crcf_set_scale`
- `audio\dsp\resamp2_crcf_synthesizer_execute` — Применить полуполосный банк синтеза к паре входных отсчётов.
- `audio\dsp\resamp2_rrrf_analyzer_execute` — Применить полуполосный банк анализа к двум последовательным временным отсчётам.
- `audio\dsp\resamp2_rrrf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\resamp2_rrrf_create` — Создать полуполосный ресемплер по прототипу фильтра.
- `audio\dsp\resamp2_rrrf_decim_execute` — Выполнить полуполосную децимацию пары последовательных временных отсчётов.
- `audio\dsp\resamp2_rrrf_destroy` — Удалить ресемплер и освободить всю внутреннюю память.
- `audio\dsp\resamp2_rrrf_get_delay` — Получить задержку фильтра ресемплера — полудлину `m`.
- `audio\dsp\resamp2_rrrf_get_scale`
- `audio\dsp\resamp2_rrrf_interp_execute` — Выполнить полуполосную интерполяцию одного отсчёта.
- `audio\dsp\resamp2_rrrf_print` — Вывести внутренние данные ресемплера в `stdout`.
- `audio\dsp\resamp2_rrrf_recreate` — Пересоздать полуполосный ресемплер с новыми свойствами.
- `audio\dsp\resamp2_rrrf_reset`
- `audio\dsp\resamp2_rrrf_set_scale`
- `audio\dsp\resamp2_rrrf_synthesizer_execute` — Применить полуполосный банк синтеза к паре входных отсчётов.


<a id="family-dsp-resamp"></a>
### Произвольное отношение частот

- `audio\dsp\resamp_cccf_adjust_rate` — Скорректировать отношение частот ресемплера.
- `audio\dsp\resamp_cccf_adjust_timing_phase` — Скорректировать временную фазу ресемплинга.
- `audio\dsp\resamp_cccf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\resamp_cccf_create` — Создать ресемплер произвольного отношения частот по прототипу фильтра.
- `audio\dsp\resamp_cccf_create_default` — Создать ресемплер с заданным отношением частот и параметрами по умолчанию.
- `audio\dsp\resamp_cccf_destroy` — Удалить ресемплер произвольного отношения частот и освободить всю внутреннюю память.
- `audio\dsp\resamp_cccf_execute` — Пересчитать частоту по одному входному отсчёту и записать результат в выходной массив.
- `audio\dsp\resamp_cccf_execute_block` — Пересчитать частоту блока входных отсчётов и записать результат в выходной массив.
- `audio\dsp\resamp_cccf_get_delay` — Получить задержку ресемплера — полудлину фильтра `m`.
- `audio\dsp\resamp_cccf_get_num_output` — Получить число выходных отсчётов по текущему состоянию и размеру входного буфера.
- `audio\dsp\resamp_cccf_get_rate` — Получить отношение частот ресемплера.
- `audio\dsp\resamp_cccf_get_scale` — Получить масштаб выходных данных ресемплера.
- `audio\dsp\resamp_cccf_print` — Вывести внутренние данные ресемплера в `stdout`.
- `audio\dsp\resamp_cccf_reset` — Сбросить внутреннее состояние ресемплера.
- `audio\dsp\resamp_cccf_set_rate` — Задать отношение частот ресемплера.
- `audio\dsp\resamp_cccf_set_scale` — Задать масштаб выходных данных ресемплера.
- `audio\dsp\resamp_cccf_set_timing_phase` — Задать временную фазу ресемплинга.
- `audio\dsp\resamp_crcf_adjust_rate` — Скорректировать отношение частот ресемплера.
- `audio\dsp\resamp_crcf_adjust_timing_phase` — Скорректировать временную фазу ресемплинга.
- `audio\dsp\resamp_crcf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\resamp_crcf_create` — Создать ресемплер произвольного отношения частот по прототипу фильтра.
- `audio\dsp\resamp_crcf_create_default` — Создать ресемплер с заданным отношением частот и параметрами по умолчанию.
- `audio\dsp\resamp_crcf_destroy` — Удалить ресемплер произвольного отношения частот и освободить всю внутреннюю память.
- `audio\dsp\resamp_crcf_execute` — Пересчитать частоту по одному входному отсчёту и записать результат в выходной массив.
- `audio\dsp\resamp_crcf_execute_block` — Пересчитать частоту блока входных отсчётов и записать результат в выходной массив.
- `audio\dsp\resamp_crcf_get_delay` — Получить задержку ресемплера — полудлину фильтра `m`.
- `audio\dsp\resamp_crcf_get_num_output` — Получить число выходных отсчётов по текущему состоянию и размеру входного буфера.
- `audio\dsp\resamp_crcf_get_rate` — Получить отношение частот ресемплера.
- `audio\dsp\resamp_crcf_get_scale` — Получить масштаб выходных данных ресемплера.
- `audio\dsp\resamp_crcf_print` — Вывести внутренние данные ресемплера в `stdout`.
- `audio\dsp\resamp_crcf_reset` — Сбросить внутреннее состояние ресемплера.
- `audio\dsp\resamp_crcf_set_rate` — Задать отношение частот ресемплера.
- `audio\dsp\resamp_crcf_set_scale` — Задать масштаб выходных данных ресемплера.
- `audio\dsp\resamp_crcf_set_timing_phase` — Задать временную фазу ресемплинга.
- `audio\dsp\resamp_rrrf_adjust_rate` — Скорректировать отношение частот ресемплера.
- `audio\dsp\resamp_rrrf_adjust_timing_phase` — Скорректировать временную фазу ресемплинга.
- `audio\dsp\resamp_rrrf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\resamp_rrrf_create` — Создать ресемплер произвольного отношения частот по прототипу фильтра.
- `audio\dsp\resamp_rrrf_create_default` — Создать ресемплер с заданным отношением частот и параметрами по умолчанию.
- `audio\dsp\resamp_rrrf_destroy` — Удалить ресемплер произвольного отношения частот и освободить всю внутреннюю память.
- `audio\dsp\resamp_rrrf_execute` — Пересчитать частоту по одному входному отсчёту и записать результат в выходной массив.
- `audio\dsp\resamp_rrrf_execute_block` — Пересчитать частоту блока входных отсчётов и записать результат в выходной массив.
- `audio\dsp\resamp_rrrf_get_delay` — Получить задержку ресемплера — полудлину фильтра `m`.
- `audio\dsp\resamp_rrrf_get_num_output` — Получить число выходных отсчётов по текущему состоянию и размеру входного буфера.
- `audio\dsp\resamp_rrrf_get_rate` — Получить отношение частот ресемплера.
- `audio\dsp\resamp_rrrf_get_scale` — Получить масштаб выходных данных ресемплера.
- `audio\dsp\resamp_rrrf_print` — Вывести внутренние данные ресемплера в `stdout`.
- `audio\dsp\resamp_rrrf_reset` — Сбросить внутреннее состояние ресемплера.
- `audio\dsp\resamp_rrrf_set_rate` — Задать отношение частот ресемплера.
- `audio\dsp\resamp_rrrf_set_scale` — Задать масштаб выходных данных ресемплера.
- `audio\dsp\resamp_rrrf_set_timing_phase` — Задать временную фазу ресемплинга.


<a id="family-dsp-rresamp"></a>
### Рациональное отношение частот

- `audio\dsp\rresamp_cccf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\rresamp_cccf_create` — Создать ресемплер с внешними коэффициентами и точным отношением частот `P/Q = interp/decim`.
- `audio\dsp\rresamp_cccf_create_default` — Создать ресемплер с точным отношением `interp/decim` и параметрами по умолчанию.
- `audio\dsp\rresamp_cccf_create_kaiser`
- `audio\dsp\rresamp_cccf_create_prototype`
- `audio\dsp\rresamp_cccf_destroy` — Удалить ресемплер и освободить всю внутреннюю память.
- `audio\dsp\rresamp_cccf_execute` — Пересчитать частоту блока с рациональным отношением частот и записать результат в выходной массив.
- `audio\dsp\rresamp_cccf_execute_block` — Обработать блок отсчётов.
- `audio\dsp\rresamp_cccf_get_P` — Получить исходный коэффициент интерполяции до сокращения на общий делитель.
- `audio\dsp\rresamp_cccf_get_Q` — Получить исходный коэффициент децимации `Q` до сокращения на общий делитель.
- `audio\dsp\rresamp_cccf_get_block_len` — Получить длину блока, определяемую общим делителем исходных коэффициентов интерполяции `P` и децимации `Q`.
- `audio\dsp\rresamp_cccf_get_decim` — Получить внутренний коэффициент децимации `Q` после сокращения на общий делитель.
- `audio\dsp\rresamp_cccf_get_delay` — Получить задержку ресемплера — полудлину фильтра `m`.
- `audio\dsp\rresamp_cccf_get_interp` — Получить внутренний коэффициент интерполяции `P` после сокращения на общий делитель.
- `audio\dsp\rresamp_cccf_get_rate` — Получить отношение частот ресемплера `r = P/Q = interp/decim`.
- `audio\dsp\rresamp_cccf_get_scale` — Получить масштаб выходных данных фильтра.
- `audio\dsp\rresamp_cccf_print` — Вывести внутренние данные ресемплера в `stdout`.
- `audio\dsp\rresamp_cccf_reset` — Сбросить внутреннее состояние ресемплера.
- `audio\dsp\rresamp_cccf_set_scale` — Задать масштаб выходных данных фильтра; по умолчанию `2 w sqrt(P/Q)`.
- `audio\dsp\rresamp_cccf_write` — Записать в буфер `Q` входных отсчётов после сокращения коэффициентов на общий делитель, не вычисляя выход.
- `audio\dsp\rresamp_crcf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\rresamp_crcf_create` — Создать ресемплер с внешними коэффициентами и точным отношением частот `P/Q = interp/decim`.
- `audio\dsp\rresamp_crcf_create_default` — Создать ресемплер с точным отношением `interp/decim` и параметрами по умолчанию.
- `audio\dsp\rresamp_crcf_create_kaiser`
- `audio\dsp\rresamp_crcf_create_prototype`
- `audio\dsp\rresamp_crcf_destroy` — Удалить ресемплер и освободить всю внутреннюю память.
- `audio\dsp\rresamp_crcf_execute` — Пересчитать частоту блока с рациональным отношением частот и записать результат в выходной массив.
- `audio\dsp\rresamp_crcf_execute_block` — Обработать блок отсчётов.
- `audio\dsp\rresamp_crcf_get_P` — Получить исходный коэффициент интерполяции до сокращения на общий делитель.
- `audio\dsp\rresamp_crcf_get_Q` — Получить исходный коэффициент децимации `Q` до сокращения на общий делитель.
- `audio\dsp\rresamp_crcf_get_block_len` — Получить длину блока, определяемую общим делителем исходных коэффициентов интерполяции `P` и децимации `Q`.
- `audio\dsp\rresamp_crcf_get_decim` — Получить внутренний коэффициент децимации `Q` после сокращения на общий делитель.
- `audio\dsp\rresamp_crcf_get_delay` — Получить задержку ресемплера — полудлину фильтра `m`.
- `audio\dsp\rresamp_crcf_get_interp` — Получить внутренний коэффициент интерполяции `P` после сокращения на общий делитель.
- `audio\dsp\rresamp_crcf_get_rate` — Получить отношение частот ресемплера `r = P/Q = interp/decim`.
- `audio\dsp\rresamp_crcf_get_scale` — Получить масштаб выходных данных фильтра.
- `audio\dsp\rresamp_crcf_print` — Вывести внутренние данные ресемплера в `stdout`.
- `audio\dsp\rresamp_crcf_reset` — Сбросить внутреннее состояние ресемплера.
- `audio\dsp\rresamp_crcf_set_scale` — Задать масштаб выходных данных фильтра; по умолчанию `2 w sqrt(P/Q)`.
- `audio\dsp\rresamp_crcf_write` — Записать в буфер `Q` входных отсчётов после сокращения коэффициентов на общий делитель, не вычисляя выход.
- `audio\dsp\rresamp_rrrf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\rresamp_rrrf_create` — Создать ресемплер с внешними коэффициентами и точным отношением частот `P/Q = interp/decim`.
- `audio\dsp\rresamp_rrrf_create_default` — Создать ресемплер с точным отношением `interp/decim` и параметрами по умолчанию.
- `audio\dsp\rresamp_rrrf_create_kaiser`
- `audio\dsp\rresamp_rrrf_create_prototype`
- `audio\dsp\rresamp_rrrf_destroy` — Удалить ресемплер и освободить всю внутреннюю память.
- `audio\dsp\rresamp_rrrf_execute` — Пересчитать частоту блока с рациональным отношением частот и записать результат в выходной массив.
- `audio\dsp\rresamp_rrrf_execute_block` — Обработать блок отсчётов.
- `audio\dsp\rresamp_rrrf_get_P` — Получить исходный коэффициент интерполяции до сокращения на общий делитель.
- `audio\dsp\rresamp_rrrf_get_Q` — Получить исходный коэффициент децимации `Q` до сокращения на общий делитель.
- `audio\dsp\rresamp_rrrf_get_block_len` — Получить длину блока, определяемую общим делителем исходных коэффициентов интерполяции `P` и децимации `Q`.
- `audio\dsp\rresamp_rrrf_get_decim` — Получить внутренний коэффициент децимации `Q` после сокращения на общий делитель.
- `audio\dsp\rresamp_rrrf_get_delay` — Получить задержку ресемплера — полудлину фильтра `m`.
- `audio\dsp\rresamp_rrrf_get_interp` — Получить внутренний коэффициент интерполяции `P` после сокращения на общий делитель.
- `audio\dsp\rresamp_rrrf_get_rate` — Получить отношение частот ресемплера `r = P/Q = interp/decim`.
- `audio\dsp\rresamp_rrrf_get_scale` — Получить масштаб выходных данных фильтра.
- `audio\dsp\rresamp_rrrf_print` — Вывести внутренние данные ресемплера в `stdout`.
- `audio\dsp\rresamp_rrrf_reset` — Сбросить внутреннее состояние ресемплера.
- `audio\dsp\rresamp_rrrf_set_scale` — Задать масштаб выходных данных фильтра; по умолчанию `2 w sqrt(P/Q)`.
- `audio\dsp\rresamp_rrrf_write` — Записать в буфер `Q` входных отсчётов после сокращения коэффициентов на общий делитель, не вычисляя выход.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
