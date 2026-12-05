# Изменение частоты дискретизации

Изменение частоты дискретизации — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Resampling меняет частоту дискретизации. Интерполяция увеличивает число отсчётов, децимация уменьшает, а рациональный преобразователь использует отношение двух целых чисел. Для произвольного отношения учитывается фактически полученное число выходных отсчётов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L4636) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-resampling"></a>
## Изменение частоты дискретизации

Изменение частоты дискретизации с интерполяцией и децимацией.


<a id="family-dsp-dds"></a>
### Синтез и перенос частоты DDS

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y` | DDS-decimator принимает `2^num_stages` входных отсчётов и записывает один; interpolator принимает один и записывает `2^num_stages`. |

- [`audio\dsp\dds_cccf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L9606) — Выполнить DDS в режиме децимации.
- [`audio\dsp\dds_cccf_get_delay_decim`](../../docs/core_catalog/bindings/audio.lm2#L15919) — Получить задержку в отсчётах в режиме децимации.
- [`audio\dsp\dds_cccf_get_delay_interp`](../../docs/core_catalog/bindings/audio.lm2#L15924) — Получить задержку в отсчётах в режиме интерполяции.
- [`audio\dsp\dds_cccf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L7345) — Выполнить DDS в режиме интерполяции.


<a id="family-dsp-equalizer"></a>
### Адаптивные эквалайзеры

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_k` | Эквалайзер принимает `_k` входных отсчётов, сдвигает историю и записывает один выходной `_y`. |

- [`audio\dsp\eqlms_cccf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L9482) — Применить эквалайзер в режиме децимации.
- [`audio\dsp\eqlms_rrrf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L8338) — Применить эквалайзер в режиме децимации.


<a id="family-dsp-msresamp"></a>
### Многоступенчатое изменение частоты

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_r`, `_type`, `_num_stages` | Отношение output/input либо направление и число каскадов с отношением `2^_num_stages`. |
| `_x`, `_nx`, `_y`, `_ny` | Вход из `_nx` отсчётов, выходной буфер и место для фактически записанного числа `_ny`. |
| `_num_input` | Число будущих входных отсчётов для расчёта требуемой вместимости выхода. |
| `_fc`, `_f0`, `_as` | Частота/полоса нормированы к частоте дискретизации; подавление `_as`/`_As` и неравномерность `_ap` задаются в dB. |

- [`audio\dsp\msresamp2_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L17734) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\msresamp2_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L5254) — Создать многоступенчатый полуполосный ресемплер в режиме дециматора или интерполятора.
- [`audio\dsp\msresamp2_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17739) — Удалить многоступенчатый полуполосный ресемплер и освободить всю внутреннюю память.
- [`audio\dsp\msresamp2_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9676) — Выполнить многоступенчатый ресемплинг с коэффициентом `M = 2^num_stages`.
- [`audio\dsp\msresamp2_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L17744) — Получить групповую задержку в выходных отсчётах.
- [`audio\dsp\msresamp2_cccf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L17749) — Получить число ступеней полуполосного ресемплинга.
- [`audio\dsp\msresamp2_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L17754) — Получить коэффициент многоступенчатого полуполосного ресемплинга.
- [`audio\dsp\msresamp2_cccf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L17759) — Получить тип ресемплинга: `LIQUID_RESAMP_DECIM` или `LIQUID_RESAMP_INTERP`.
- [`audio\dsp\msresamp2_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L17764) — Вывести внутренние данные многоступенчатого ресемплера в `stdout`.
- [`audio\dsp\msresamp2_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L17769) — Сбросить внутреннее состояние многоступенчатого ресемплера.
- [`audio\dsp\msresamp2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L17774) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\msresamp2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L5259) — Создать многоступенчатый полуполосный ресемплер в режиме дециматора или интерполятора.
- [`audio\dsp\msresamp2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17779) — Удалить многоступенчатый полуполосный ресемплер и освободить всю внутреннюю память.
- [`audio\dsp\msresamp2_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9681) — Выполнить многоступенчатый ресемплинг с коэффициентом `M = 2^num_stages`.
- [`audio\dsp\msresamp2_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L17784) — Получить групповую задержку в выходных отсчётах.
- [`audio\dsp\msresamp2_crcf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L17789) — Получить число ступеней полуполосного ресемплинга.
- [`audio\dsp\msresamp2_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L17794) — Получить коэффициент многоступенчатого полуполосного ресемплинга.
- [`audio\dsp\msresamp2_crcf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L17799) — Получить тип ресемплинга: `LIQUID_RESAMP_DECIM` или `LIQUID_RESAMP_INTERP`.
- [`audio\dsp\msresamp2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L17804) — Вывести внутренние данные многоступенчатого ресемплера в `stdout`.
- [`audio\dsp\msresamp2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L17809) — Сбросить внутреннее состояние многоступенчатого ресемплера.
- [`audio\dsp\msresamp2_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L17814) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\msresamp2_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L5264) — Создать многоступенчатый полуполосный ресемплер в режиме дециматора или интерполятора.
- [`audio\dsp\msresamp2_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17819) — Удалить многоступенчатый полуполосный ресемплер и освободить всю внутреннюю память.
- [`audio\dsp\msresamp2_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L8613) — Выполнить многоступенчатый ресемплинг с коэффициентом `M = 2^num_stages`.
- [`audio\dsp\msresamp2_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L17824) — Получить групповую задержку в выходных отсчётах.
- [`audio\dsp\msresamp2_rrrf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L17829) — Получить число ступеней полуполосного ресемплинга.
- [`audio\dsp\msresamp2_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L17834) — Получить коэффициент многоступенчатого полуполосного ресемплинга.
- [`audio\dsp\msresamp2_rrrf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L17839) — Получить тип ресемплинга: `LIQUID_RESAMP_DECIM` или `LIQUID_RESAMP_INTERP`.
- [`audio\dsp\msresamp2_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L17844) — Вывести внутренние данные многоступенчатого ресемплера в `stdout`.
- [`audio\dsp\msresamp2_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L17849) — Сбросить внутреннее состояние многоступенчатого ресемплера.
- [`audio\dsp\msresamp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L17854) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\msresamp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L4791) — Создать многоступенчатый ресемплер произвольного отношения частот.
- [`audio\dsp\msresamp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17859) — Удалить многоступенчатый ресемплер произвольного отношения частот.
- [`audio\dsp\msresamp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9381) — Применить многоступенчатый ресемплер к одному или нескольким отсчётам.
- [`audio\dsp\msresamp_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L17864) — Получить задержку фильтра в выходных отсчётах.
- [`audio\dsp\msresamp_cccf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L10238) — Получить число выходных отсчётов по текущему состоянию и размеру входного буфера.
- [`audio\dsp\msresamp_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L17869) — Получить общее отношение частот ресемплинга.
- [`audio\dsp\msresamp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L17874) — Вывести внутренние данные многоступенчатого ресемплера в `stdout`.
- [`audio\dsp\msresamp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L17879) — Сбросить внутреннее состояние многоступенчатого ресемплера.
- [`audio\dsp\msresamp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L17884) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\msresamp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L4796) — Создать многоступенчатый ресемплер произвольного отношения частот.
- [`audio\dsp\msresamp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17889) — Удалить многоступенчатый ресемплер произвольного отношения частот.
- [`audio\dsp\msresamp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9386) — Применить многоступенчатый ресемплер к одному или нескольким отсчётам.
- [`audio\dsp\msresamp_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L17894) — Получить задержку фильтра в выходных отсчётах.
- [`audio\dsp\msresamp_crcf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L10243) — Получить число выходных отсчётов по текущему состоянию и размеру входного буфера.
- [`audio\dsp\msresamp_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L17899) — Получить общее отношение частот ресемплинга.
- [`audio\dsp\msresamp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L17904) — Вывести внутренние данные многоступенчатого ресемплера в `stdout`.
- [`audio\dsp\msresamp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L17909) — Сбросить внутреннее состояние многоступенчатого ресемплера.
- [`audio\dsp\msresamp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L17914) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\msresamp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L4801) — Создать многоступенчатый ресемплер произвольного отношения частот.
- [`audio\dsp\msresamp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17919) — Удалить многоступенчатый ресемплер произвольного отношения частот.
- [`audio\dsp\msresamp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L8745) — Применить многоступенчатый ресемплер к одному или нескольким отсчётам.
- [`audio\dsp\msresamp_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L17924) — Получить задержку фильтра в выходных отсчётах.
- [`audio\dsp\msresamp_rrrf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L10248) — Получить число выходных отсчётов по текущему состоянию и размеру входного буфера.
- [`audio\dsp\msresamp_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L17929) — Получить общее отношение частот ресемплинга.
- [`audio\dsp\msresamp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L17934) — Вывести внутренние данные многоступенчатого ресемплера в `stdout`.
- [`audio\dsp\msresamp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L17939) — Сбросить внутреннее состояние многоступенчатого ресемплера.


<a id="family-dsp-polynomial"></a>
### Полиномы

| Аргументы | Назначение и использование |
| --- | --- |
| `_x`, `_y`, `_n` | Координаты и значения `_n` известных точек интерполяции. |
| `_x0` | Координата, в которой вычисляется интерполированное значение. |

- [`audio\dsp\poly_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L11093) — Выполнить интерполяцию Lagrange без промежуточного вычисления коэффициентов.
- [`audio\dsp\polyc_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L12411) — Выполнить интерполяцию Lagrange без промежуточного вычисления коэффициентов.
- [`audio\dsp\polycf_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L12416) — Выполнить интерполяцию Lagrange без промежуточного вычисления коэффициентов.
- [`audio\dsp\polyf_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L11107) — Выполнить интерполяцию Lagrange без промежуточного вычисления коэффициентов.


<a id="family-dsp-resamp2"></a>
### Изменение частоты в два раза

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y` | Децимация читает два отсчёта и записывает один; интерполяция читает один и записывает два. |
| `_m`, `_f0`, `_as` | Полудлина фильтра, нормированная центральная частота и подавление в dB. |
| `_scale` | Множитель выходных отсчётов: значение для `set_scale`, место для результата `get_scale`. |

- [`audio\dsp\resamp2_cccf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L9691) — Применить полуполосный банк анализа к двум последовательным временным отсчётам.
- [`audio\dsp\resamp2_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L18494) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\resamp2_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L13555) — Создать полуполосный ресемплер по прототипу фильтра.
- [`audio\dsp\resamp2_cccf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L9696) — Выполнить полуполосную децимацию пары последовательных временных отсчётов.
- [`audio\dsp\resamp2_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18499) — Удалить ресемплер и освободить всю внутреннюю память.
- [`audio\dsp\resamp2_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L18504) — Получить задержку фильтра ресемплера — полудлину `m`.
- [`audio\dsp\resamp2_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L9084)
- [`audio\dsp\resamp2_cccf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L7430) — Выполнить полуполосную интерполяцию одного отсчёта.
- [`audio\dsp\resamp2_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L18509) — Вывести внутренние данные ресемплера в `stdout`.
- [`audio\dsp\resamp2_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L10351) — Пересоздать полуполосный ресемплер с новыми свойствами.
- [`audio\dsp\resamp2_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L18514)
- [`audio\dsp\resamp2_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L19733)
- [`audio\dsp\resamp2_cccf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L9701) — Применить полуполосный банк синтеза к паре входных отсчётов.
- [`audio\dsp\resamp2_crcf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L9706) — Применить полуполосный банк анализа к двум последовательным временным отсчётам.
- [`audio\dsp\resamp2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L18519) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\resamp2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L13560) — Создать полуполосный ресемплер по прототипу фильтра.
- [`audio\dsp\resamp2_crcf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L9711) — Выполнить полуполосную децимацию пары последовательных временных отсчётов.
- [`audio\dsp\resamp2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18524) — Удалить ресемплер и освободить всю внутреннюю память.
- [`audio\dsp\resamp2_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L18529) — Получить задержку фильтра ресемплера — полудлину `m`.
- [`audio\dsp\resamp2_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L8068)
- [`audio\dsp\resamp2_crcf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L7435) — Выполнить полуполосную интерполяцию одного отсчёта.
- [`audio\dsp\resamp2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L18534) — Вывести внутренние данные ресемплера в `stdout`.
- [`audio\dsp\resamp2_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L10356) — Пересоздать полуполосный ресемплер с новыми свойствами.
- [`audio\dsp\resamp2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L18539)
- [`audio\dsp\resamp2_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L6332)
- [`audio\dsp\resamp2_crcf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L9716) — Применить полуполосный банк синтеза к паре входных отсчётов.
- [`audio\dsp\resamp2_rrrf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L8618) — Применить полуполосный банк анализа к двум последовательным временным отсчётам.
- [`audio\dsp\resamp2_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L18544) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\resamp2_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L13565) — Создать полуполосный ресемплер по прототипу фильтра.
- [`audio\dsp\resamp2_rrrf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L8623) — Выполнить полуполосную децимацию пары последовательных временных отсчётов.
- [`audio\dsp\resamp2_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18549) — Удалить ресемплер и освободить всю внутреннюю память.
- [`audio\dsp\resamp2_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L18554) — Получить задержку фильтра ресемплера — полудлину `m`.
- [`audio\dsp\resamp2_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L8073)
- [`audio\dsp\resamp2_rrrf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L6823) — Выполнить полуполосную интерполяцию одного отсчёта.
- [`audio\dsp\resamp2_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L18559) — Вывести внутренние данные ресемплера в `stdout`.
- [`audio\dsp\resamp2_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L10361) — Пересоздать полуполосный ресемплер с новыми свойствами.
- [`audio\dsp\resamp2_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L18564)
- [`audio\dsp\resamp2_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L6337)
- [`audio\dsp\resamp2_rrrf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L8628) — Применить полуполосный банк синтеза к паре входных отсчётов.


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

- [`audio\dsp\resamp_cccf_adjust_rate`](../../docs/core_catalog/bindings/audio.lm2#L6084) — Скорректировать отношение частот ресемплера.
- [`audio\dsp\resamp_cccf_adjust_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L5815) — Скорректировать временную фазу ресемплинга.
- [`audio\dsp\resamp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L18569) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\resamp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L5186) — Создать ресемплер произвольного отношения частот по прототипу фильтра.
- [`audio\dsp\resamp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L4811) — Создать ресемплер с заданным отношением частот и параметрами по умолчанию.
- [`audio\dsp\resamp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18574) — Удалить ресемплер произвольного отношения частот и освободить всю внутреннюю память.
- [`audio\dsp\resamp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L7294) — Пересчитать частоту по одному входному отсчёту и записать результат в выходной массив.
- [`audio\dsp\resamp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9391) — Пересчитать частоту блока входных отсчётов и записать результат в выходной массив.
- [`audio\dsp\resamp_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L18579) — Получить задержку ресемплера — полудлину фильтра `m`.
- [`audio\dsp\resamp_cccf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L10253) — Получить число выходных отсчётов по текущему состоянию и размеру входного буфера.
- [`audio\dsp\resamp_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L18584) — Получить отношение частот ресемплера.
- [`audio\dsp\resamp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L9089) — Получить масштаб выходных данных ресемплера.
- [`audio\dsp\resamp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L18589) — Вывести внутренние данные ресемплера в `stdout`.
- [`audio\dsp\resamp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L18594) — Сбросить внутреннее состояние ресемплера.
- [`audio\dsp\resamp_cccf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L6195) — Задать отношение частот ресемплера.
- [`audio\dsp\resamp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L19738) — Задать масштаб выходных данных ресемплера.
- [`audio\dsp\resamp_cccf_set_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L6379) — Задать временную фазу ресемплинга.
- [`audio\dsp\resamp_crcf_adjust_rate`](../../docs/core_catalog/bindings/audio.lm2#L6089) — Скорректировать отношение частот ресемплера.
- [`audio\dsp\resamp_crcf_adjust_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L5820) — Скорректировать временную фазу ресемплинга.
- [`audio\dsp\resamp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L18599) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\resamp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L5191) — Создать ресемплер произвольного отношения частот по прототипу фильтра.
- [`audio\dsp\resamp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L4816) — Создать ресемплер с заданным отношением частот и параметрами по умолчанию.
- [`audio\dsp\resamp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18604) — Удалить ресемплер произвольного отношения частот и освободить всю внутреннюю память.
- [`audio\dsp\resamp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L7299) — Пересчитать частоту по одному входному отсчёту и записать результат в выходной массив.
- [`audio\dsp\resamp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9396) — Пересчитать частоту блока входных отсчётов и записать результат в выходной массив.
- [`audio\dsp\resamp_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L18609) — Получить задержку ресемплера — полудлину фильтра `m`.
- [`audio\dsp\resamp_crcf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L10258) — Получить число выходных отсчётов по текущему состоянию и размеру входного буфера.
- [`audio\dsp\resamp_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L18614) — Получить отношение частот ресемплера.
- [`audio\dsp\resamp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L8078) — Получить масштаб выходных данных ресемплера.
- [`audio\dsp\resamp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L18619) — Вывести внутренние данные ресемплера в `stdout`.
- [`audio\dsp\resamp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L18624) — Сбросить внутреннее состояние ресемплера.
- [`audio\dsp\resamp_crcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L6200) — Задать отношение частот ресемплера.
- [`audio\dsp\resamp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L6342) — Задать масштаб выходных данных ресемплера.
- [`audio\dsp\resamp_crcf_set_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L6384) — Задать временную фазу ресемплинга.
- [`audio\dsp\resamp_rrrf_adjust_rate`](../../docs/core_catalog/bindings/audio.lm2#L6094) — Скорректировать отношение частот ресемплера.
- [`audio\dsp\resamp_rrrf_adjust_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L5825) — Скорректировать временную фазу ресемплинга.
- [`audio\dsp\resamp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L18629) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\resamp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L5196) — Создать ресемплер произвольного отношения частот по прототипу фильтра.
- [`audio\dsp\resamp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L4821) — Создать ресемплер с заданным отношением частот и параметрами по умолчанию.
- [`audio\dsp\resamp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18634) — Удалить ресемплер произвольного отношения частот и освободить всю внутреннюю память.
- [`audio\dsp\resamp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L6850) — Пересчитать частоту по одному входному отсчёту и записать результат в выходной массив.
- [`audio\dsp\resamp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L8750) — Пересчитать частоту блока входных отсчётов и записать результат в выходной массив.
- [`audio\dsp\resamp_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L18639) — Получить задержку ресемплера — полудлину фильтра `m`.
- [`audio\dsp\resamp_rrrf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L10263) — Получить число выходных отсчётов по текущему состоянию и размеру входного буфера.
- [`audio\dsp\resamp_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L18644) — Получить отношение частот ресемплера.
- [`audio\dsp\resamp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L8083) — Получить масштаб выходных данных ресемплера.
- [`audio\dsp\resamp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L18649) — Вывести внутренние данные ресемплера в `stdout`.
- [`audio\dsp\resamp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L18654) — Сбросить внутреннее состояние ресемплера.
- [`audio\dsp\resamp_rrrf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L6205) — Задать отношение частот ресемплера.
- [`audio\dsp\resamp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L6347) — Задать масштаб выходных данных ресемплера.
- [`audio\dsp\resamp_rrrf_set_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L6389) — Задать временную фазу ресемплинга.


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

- [`audio\dsp\rresamp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L18659) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\rresamp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L14807) — Создать ресемплер с внешними коэффициентами и точным отношением частот `P/Q = interp/decim`.
- [`audio\dsp\rresamp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L20551) — Создать ресемплер с точным отношением `interp/decim` и параметрами по умолчанию.
- [`audio\dsp\rresamp_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L14702)
- [`audio\dsp\rresamp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L5515)
- [`audio\dsp\rresamp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18664) — Удалить ресемплер и освободить всю внутреннюю память.
- [`audio\dsp\rresamp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9721) — Пересчитать частоту блока с рациональным отношением частот и записать результат в выходной массив.
- [`audio\dsp\rresamp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9356) — Обработать блок отсчётов.
- [`audio\dsp\rresamp_cccf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L18669) — Получить исходный коэффициент интерполяции до сокращения на общий делитель.
- [`audio\dsp\rresamp_cccf_get_Q`](../../docs/core_catalog/bindings/audio.lm2#L18674) — Получить исходный коэффициент децимации `Q` до сокращения на общий делитель.
- [`audio\dsp\rresamp_cccf_get_block_len`](../../docs/core_catalog/bindings/audio.lm2#L18679) — Получить длину блока, определяемую общим делителем исходных коэффициентов интерполяции `P` и децимации `Q`.
- [`audio\dsp\rresamp_cccf_get_decim`](../../docs/core_catalog/bindings/audio.lm2#L18684) — Получить внутренний коэффициент децимации `Q` после сокращения на общий делитель.
- [`audio\dsp\rresamp_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L18689) — Получить задержку ресемплера — полудлину фильтра `m`.
- [`audio\dsp\rresamp_cccf_get_interp`](../../docs/core_catalog/bindings/audio.lm2#L18694) — Получить внутренний коэффициент интерполяции `P` после сокращения на общий делитель.
- [`audio\dsp\rresamp_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L18699) — Получить отношение частот ресемплера `r = P/Q = interp/decim`.
- [`audio\dsp\rresamp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L9094) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\rresamp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L18704) — Вывести внутренние данные ресемплера в `stdout`.
- [`audio\dsp\rresamp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L18709) — Сбросить внутреннее состояние ресемплера.
- [`audio\dsp\rresamp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L19743) — Задать масштаб выходных данных фильтра; по умолчанию `2 w sqrt(P/Q)`.
- [`audio\dsp\rresamp_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L9011) — Записать в буфер `Q` входных отсчётов после сокращения коэффициентов на общий делитель, не вычисляя выход.
- [`audio\dsp\rresamp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L18714) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\rresamp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L14752) — Создать ресемплер с внешними коэффициентами и точным отношением частот `P/Q = interp/decim`.
- [`audio\dsp\rresamp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L20556) — Создать ресемплер с точным отношением `interp/decim` и параметрами по умолчанию.
- [`audio\dsp\rresamp_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L14707)
- [`audio\dsp\rresamp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L5520)
- [`audio\dsp\rresamp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18719) — Удалить ресемплер и освободить всю внутреннюю память.
- [`audio\dsp\rresamp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9726) — Пересчитать частоту блока с рациональным отношением частот и записать результат в выходной массив.
- [`audio\dsp\rresamp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9361) — Обработать блок отсчётов.
- [`audio\dsp\rresamp_crcf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L18724) — Получить исходный коэффициент интерполяции до сокращения на общий делитель.
- [`audio\dsp\rresamp_crcf_get_Q`](../../docs/core_catalog/bindings/audio.lm2#L18729) — Получить исходный коэффициент децимации `Q` до сокращения на общий делитель.
- [`audio\dsp\rresamp_crcf_get_block_len`](../../docs/core_catalog/bindings/audio.lm2#L18734) — Получить длину блока, определяемую общим делителем исходных коэффициентов интерполяции `P` и децимации `Q`.
- [`audio\dsp\rresamp_crcf_get_decim`](../../docs/core_catalog/bindings/audio.lm2#L18739) — Получить внутренний коэффициент децимации `Q` после сокращения на общий делитель.
- [`audio\dsp\rresamp_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L18744) — Получить задержку ресемплера — полудлину фильтра `m`.
- [`audio\dsp\rresamp_crcf_get_interp`](../../docs/core_catalog/bindings/audio.lm2#L18749) — Получить внутренний коэффициент интерполяции `P` после сокращения на общий делитель.
- [`audio\dsp\rresamp_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L18754) — Получить отношение частот ресемплера `r = P/Q = interp/decim`.
- [`audio\dsp\rresamp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L8088) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\rresamp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L18759) — Вывести внутренние данные ресемплера в `stdout`.
- [`audio\dsp\rresamp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L18764) — Сбросить внутреннее состояние ресемплера.
- [`audio\dsp\rresamp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L6352) — Задать масштаб выходных данных фильтра; по умолчанию `2 w sqrt(P/Q)`.
- [`audio\dsp\rresamp_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L9016) — Записать в буфер `Q` входных отсчётов после сокращения коэффициентов на общий делитель, не вычисляя выход.
- [`audio\dsp\rresamp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L18769) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\rresamp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L14757) — Создать ресемплер с внешними коэффициентами и точным отношением частот `P/Q = interp/decim`.
- [`audio\dsp\rresamp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L20561) — Создать ресемплер с точным отношением `interp/decim` и параметрами по умолчанию.
- [`audio\dsp\rresamp_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L14712)
- [`audio\dsp\rresamp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L5525)
- [`audio\dsp\rresamp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18774) — Удалить ресемплер и освободить всю внутреннюю память.
- [`audio\dsp\rresamp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L8633) — Пересчитать частоту блока с рациональным отношением частот и записать результат в выходной массив.
- [`audio\dsp\rresamp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L8730) — Обработать блок отсчётов.
- [`audio\dsp\rresamp_rrrf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L18779) — Получить исходный коэффициент интерполяции до сокращения на общий делитель.
- [`audio\dsp\rresamp_rrrf_get_Q`](../../docs/core_catalog/bindings/audio.lm2#L18784) — Получить исходный коэффициент децимации `Q` до сокращения на общий делитель.
- [`audio\dsp\rresamp_rrrf_get_block_len`](../../docs/core_catalog/bindings/audio.lm2#L18789) — Получить длину блока, определяемую общим делителем исходных коэффициентов интерполяции `P` и децимации `Q`.
- [`audio\dsp\rresamp_rrrf_get_decim`](../../docs/core_catalog/bindings/audio.lm2#L18794) — Получить внутренний коэффициент децимации `Q` после сокращения на общий делитель.
- [`audio\dsp\rresamp_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L18799) — Получить задержку ресемплера — полудлину фильтра `m`.
- [`audio\dsp\rresamp_rrrf_get_interp`](../../docs/core_catalog/bindings/audio.lm2#L18804) — Получить внутренний коэффициент интерполяции `P` после сокращения на общий делитель.
- [`audio\dsp\rresamp_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L18809) — Получить отношение частот ресемплера `r = P/Q = interp/decim`.
- [`audio\dsp\rresamp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L8093) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\rresamp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L18814) — Вывести внутренние данные ресемплера в `stdout`.
- [`audio\dsp\rresamp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L18819) — Сбросить внутреннее состояние ресемплера.
- [`audio\dsp\rresamp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L6357) — Задать масштаб выходных данных фильтра; по умолчанию `2 w sqrt(P/Q)`.
- [`audio\dsp\rresamp_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L7747) — Записать в буфер `Q` входных отсчётов после сокращения коэффициентов на общий делитель, не вычисляя выход.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
