# Усиление и автоматическая регулировка

Усиление и автоматическая регулировка — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Группа: `audio\dsp`.

AGC оценивает уровень входного сигнала и изменяет усиление. Сначала задайте параметры реакции, затем передавайте отсчёты или блоки. Оценки уровня, состояние squelch и текущее усиление можно читать из того же объекта.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-gain"></a>
## Усиление и автоматическая регулировка


<a id="family-dsp-agc"></a>
### Автоматическая регулировка усиления

- `audio\dsp\agc_crcf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\agc_crcf_create` — Создать объект автоматической регулировки усиления.
- `audio\dsp\agc_crcf_destroy` — Удалить объект и освободить всю внутреннюю память.
- `audio\dsp\agc_crcf_execute` — Применить автоматическую регулировку усиления к одному отсчёту.
- `audio\dsp\agc_crcf_execute_block` — Применить автоматическую регулировку усиления к блоку `_x` и записать результат в массив `_y` той же длины.
- `audio\dsp\agc_crcf_get_bandwidth` — Получить ширину полосы фильтра петли автоматической регулировки усиления.
- `audio\dsp\agc_crcf_get_gain` — Получить текущее линейное усиление входного сигнала.
- `audio\dsp\agc_crcf_get_rssi`
- `audio\dsp\agc_crcf_get_scale` — Получить линейный масштаб каждого выходного отсчёта.
- `audio\dsp\agc_crcf_get_signal_level` — Получить оценку энергии входного сигнала относительно единицы.
- `audio\dsp\agc_crcf_init` — Оценить уровень сигнала и инициализировать усиление по входному массиву.
- `audio\dsp\agc_crcf_is_locked` — Получить состояние фиксации автоматической регулировки усиления.
- `audio\dsp\agc_crcf_lock`
- `audio\dsp\agc_crcf_print` — Вывести свойства объекта: RSSI, ширину полосы петли, состояние фиксации и шумоподавления.
- `audio\dsp\agc_crcf_reset` — Сбросить оценки усиления и уровня сигнала, фиксацию и шумоподавитель; выключенный шумоподавитель остаётся выключенным, включённый переходит в `LIQUID_AGC_SQUELCH_ENABLED`.
- `audio\dsp\agc_crcf_set_bandwidth` — Задать ширину полосы фильтра петли, определяющую время нарастания и восстановления.
- `audio\dsp\agc_crcf_set_gain` — Задать внутреннее линейное усиление автоматической регулировки.
- `audio\dsp\agc_crcf_set_rssi` — Задать оценку RSSI входного сигнала в децибелах.
- `audio\dsp\agc_crcf_set_scale` — Задать линейный масштаб выходного сигнала автоматической регулировки усиления.
- `audio\dsp\agc_crcf_set_signal_level` — Задать явную линейную оценку уровня входного сигнала для автоматической регулировки усиления.
- `audio\dsp\agc_crcf_squelch_disable`
- `audio\dsp\agc_crcf_squelch_enable`
- `audio\dsp\agc_crcf_squelch_get_status` — Получить состояние шумоподавителя, например `LIQUID_AGC_SQUELCH_TIMEOUT`.
- `audio\dsp\agc_crcf_squelch_get_threshold` — Получить порог шумоподавителя в децибелах.
- `audio\dsp\agc_crcf_squelch_get_timeout` — Получить время ожидания шумоподавителя в отсчётах.
- `audio\dsp\agc_crcf_squelch_is_enabled`
- `audio\dsp\agc_crcf_squelch_set_threshold` — Задать порог включения и выключения шумоподавителя.
- `audio\dsp\agc_crcf_squelch_set_timeout` — Задать время ожидания перед включением шумоподавителя.
- `audio\dsp\agc_crcf_unlock` — Снять фиксацию автоматической регулировки усиления и возобновить коррекцию амплитуды.
- `audio\dsp\agc_rrrf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\agc_rrrf_create` — Создать объект автоматической регулировки усиления.
- `audio\dsp\agc_rrrf_destroy` — Удалить объект и освободить всю внутреннюю память.
- `audio\dsp\agc_rrrf_execute` — Применить автоматическую регулировку усиления к одному отсчёту.
- `audio\dsp\agc_rrrf_execute_block` — Применить автоматическую регулировку усиления к блоку `_x` и записать результат в массив `_y` той же длины.
- `audio\dsp\agc_rrrf_get_bandwidth` — Получить ширину полосы фильтра петли автоматической регулировки усиления.
- `audio\dsp\agc_rrrf_get_gain` — Получить текущее линейное усиление входного сигнала.
- `audio\dsp\agc_rrrf_get_rssi`
- `audio\dsp\agc_rrrf_get_scale` — Получить линейный масштаб каждого выходного отсчёта.
- `audio\dsp\agc_rrrf_get_signal_level` — Получить оценку энергии входного сигнала относительно единицы.
- `audio\dsp\agc_rrrf_init` — Оценить уровень сигнала и инициализировать усиление по входному массиву.
- `audio\dsp\agc_rrrf_is_locked` — Получить состояние фиксации автоматической регулировки усиления.
- `audio\dsp\agc_rrrf_lock`
- `audio\dsp\agc_rrrf_print` — Вывести свойства объекта: RSSI, ширину полосы петли, состояние фиксации и шумоподавления.
- `audio\dsp\agc_rrrf_reset` — Сбросить оценки усиления и уровня сигнала, фиксацию и шумоподавитель; выключенный шумоподавитель остаётся выключенным, включённый переходит в `LIQUID_AGC_SQUELCH_ENABLED`.
- `audio\dsp\agc_rrrf_set_bandwidth` — Задать ширину полосы фильтра петли, определяющую время нарастания и восстановления.
- `audio\dsp\agc_rrrf_set_gain` — Задать внутреннее линейное усиление автоматической регулировки.
- `audio\dsp\agc_rrrf_set_rssi` — Задать оценку RSSI входного сигнала в децибелах.
- `audio\dsp\agc_rrrf_set_scale` — Задать линейный масштаб выходного сигнала автоматической регулировки усиления.
- `audio\dsp\agc_rrrf_set_signal_level` — Задать явную линейную оценку уровня входного сигнала для автоматической регулировки усиления.
- `audio\dsp\agc_rrrf_squelch_disable`
- `audio\dsp\agc_rrrf_squelch_enable`
- `audio\dsp\agc_rrrf_squelch_get_status` — Получить состояние шумоподавителя, например `LIQUID_AGC_SQUELCH_TIMEOUT`.
- `audio\dsp\agc_rrrf_squelch_get_threshold` — Получить порог шумоподавителя в децибелах.
- `audio\dsp\agc_rrrf_squelch_get_timeout` — Получить время ожидания шумоподавителя в отсчётах.
- `audio\dsp\agc_rrrf_squelch_is_enabled`
- `audio\dsp\agc_rrrf_squelch_set_threshold` — Задать порог включения и выключения шумоподавителя.
- `audio\dsp\agc_rrrf_squelch_set_timeout` — Задать время ожидания перед включением шумоподавителя.
- `audio\dsp\agc_rrrf_unlock` — Снять фиксацию автоматической регулировки усиления и возобновить коррекцию амплитуды.


<a id="family-dsp-compand"></a>
### Компрессия и экспандирование μ-law

- `audio\dsp\compress_cf_mulaw`
- `audio\dsp\compress_mulaw`
- `audio\dsp\expand_cf_mulaw`
- `audio\dsp\expand_mulaw`


<a id="family-dsp-polynomial"></a>
### Полиномы

- `audio\dsp\poly_expandbinomial` — Разложить `(1+x)^n` по степеням `x`.
- `audio\dsp\poly_expandbinomial_pm` — Разложить `(1+x)^m (1-x)^k` по степеням `x`.
- `audio\dsp\poly_expandroots`
- `audio\dsp\poly_expandroots2`
- `audio\dsp\polyc_expandbinomial` — Разложить `(1+x)^n` по степеням `x`.
- `audio\dsp\polyc_expandbinomial_pm` — Разложить `(1+x)^m (1-x)^k` по степеням `x`.
- `audio\dsp\polyc_expandroots`
- `audio\dsp\polyc_expandroots2`
- `audio\dsp\polycf_expandbinomial` — Разложить `(1+x)^n` по степеням `x`.
- `audio\dsp\polycf_expandbinomial_pm` — Разложить `(1+x)^m (1-x)^k` по степеням `x`.
- `audio\dsp\polycf_expandroots`
- `audio\dsp\polycf_expandroots2`
- `audio\dsp\polyf_expandbinomial` — Разложить `(1+x)^n` по степеням `x`.
- `audio\dsp\polyf_expandbinomial_pm` — Разложить `(1+x)^m (1-x)^k` по степеням `x`.
- `audio\dsp\polyf_expandroots`
- `audio\dsp\polyf_expandroots2`


<a id="family-dsp-smatrix"></a>
### Разреженные матрицы

- `audio\dsp\smatrixb_print_expanded` — Вывести разреженную матрицу в развёрнутом виде в `stdout`.
- `audio\dsp\smatrixf_print_expanded` — Вывести разреженную матрицу в развёрнутом виде в `stdout`.
- `audio\dsp\smatrixi_print_expanded` — Вывести разреженную матрицу в развёрнутом виде в `stdout`.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
