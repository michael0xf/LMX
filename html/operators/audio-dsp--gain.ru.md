# Усиление и автоматическая регулировка

Усиление и автоматическая регулировка — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Группа: `audio\dsp`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | [Каталог](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx) |

<a id="purpose-gain"></a>
## Усиление и автоматическая регулировка

- [`audio\dsp\agc_crcf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L438) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\agc_crcf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L439) — Создать объект автоматической регулировки усиления.
- [`audio\dsp\agc_crcf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L440) — Удалить объект и освободить всю внутреннюю память.
- [`audio\dsp\agc_crcf_execute`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L441) — Применить автоматическую регулировку усиления к одному отсчёту.
- [`audio\dsp\agc_crcf_execute_block`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L442) — Применить автоматическую регулировку усиления к блоку `_x` и записать результат в массив `_y` той же длины.
- [`audio\dsp\agc_crcf_get_bandwidth`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L443) — Получить ширину полосы фильтра петли автоматической регулировки усиления.
- [`audio\dsp\agc_crcf_get_gain`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L444) — Получить текущее линейное усиление входного сигнала.
- [`audio\dsp\agc_crcf_get_rssi`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L445)
- [`audio\dsp\agc_crcf_get_scale`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L446) — Получить линейный масштаб каждого выходного отсчёта.
- [`audio\dsp\agc_crcf_get_signal_level`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L447) — Получить оценку энергии входного сигнала относительно единицы.
- [`audio\dsp\agc_crcf_init`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L448) — Оценить уровень сигнала и инициализировать усиление по входному массиву.
- [`audio\dsp\agc_crcf_is_locked`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L449) — Получить состояние фиксации автоматической регулировки усиления.
- [`audio\dsp\agc_crcf_lock`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L450)
- [`audio\dsp\agc_crcf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L451) — Вывести свойства объекта: RSSI, ширину полосы петли, состояние фиксации и шумоподавления.
- [`audio\dsp\agc_crcf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L452) — Сбросить оценки усиления и уровня сигнала, фиксацию и шумоподавитель; выключенный шумоподавитель остаётся выключенным, включённый переходит в `LIQUID_AGC_SQUELCH_ENABLED`.
- [`audio\dsp\agc_crcf_set_bandwidth`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L453) — Задать ширину полосы фильтра петли, определяющую время нарастания и восстановления.
- [`audio\dsp\agc_crcf_set_gain`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L454) — Задать внутреннее линейное усиление автоматической регулировки.
- [`audio\dsp\agc_crcf_set_rssi`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L455) — Задать оценку RSSI входного сигнала в децибелах.
- [`audio\dsp\agc_crcf_set_scale`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L456) — Задать линейный масштаб выходного сигнала автоматической регулировки усиления.
- [`audio\dsp\agc_crcf_set_signal_level`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L457) — Задать явную линейную оценку уровня входного сигнала для автоматической регулировки усиления.
- [`audio\dsp\agc_crcf_squelch_disable`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L458)
- [`audio\dsp\agc_crcf_squelch_enable`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L459)
- [`audio\dsp\agc_crcf_squelch_get_status`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L460) — Получить состояние шумоподавителя, например `LIQUID_AGC_SQUELCH_TIMEOUT`.
- [`audio\dsp\agc_crcf_squelch_get_threshold`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L461) — Получить порог шумоподавителя в децибелах.
- [`audio\dsp\agc_crcf_squelch_get_timeout`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L462) — Получить время ожидания шумоподавителя в отсчётах.
- [`audio\dsp\agc_crcf_squelch_is_enabled`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L463)
- [`audio\dsp\agc_crcf_squelch_set_threshold`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L464) — Задать порог включения и выключения шумоподавителя.
- [`audio\dsp\agc_crcf_squelch_set_timeout`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L465) — Задать время ожидания перед включением шумоподавителя.
- [`audio\dsp\agc_crcf_unlock`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L466) — Снять фиксацию автоматической регулировки усиления и возобновить коррекцию амплитуды.
- [`audio\dsp\agc_rrrf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L467) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\agc_rrrf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L468) — Создать объект автоматической регулировки усиления.
- [`audio\dsp\agc_rrrf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L469) — Удалить объект и освободить всю внутреннюю память.
- [`audio\dsp\agc_rrrf_execute`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L470) — Применить автоматическую регулировку усиления к одному отсчёту.
- [`audio\dsp\agc_rrrf_execute_block`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L471) — Применить автоматическую регулировку усиления к блоку `_x` и записать результат в массив `_y` той же длины.
- [`audio\dsp\agc_rrrf_get_bandwidth`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L472) — Получить ширину полосы фильтра петли автоматической регулировки усиления.
- [`audio\dsp\agc_rrrf_get_gain`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L473) — Получить текущее линейное усиление входного сигнала.
- [`audio\dsp\agc_rrrf_get_rssi`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L474)
- [`audio\dsp\agc_rrrf_get_scale`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L475) — Получить линейный масштаб каждого выходного отсчёта.
- [`audio\dsp\agc_rrrf_get_signal_level`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L476) — Получить оценку энергии входного сигнала относительно единицы.
- [`audio\dsp\agc_rrrf_init`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L477) — Оценить уровень сигнала и инициализировать усиление по входному массиву.
- [`audio\dsp\agc_rrrf_is_locked`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L478) — Получить состояние фиксации автоматической регулировки усиления.
- [`audio\dsp\agc_rrrf_lock`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L479)
- [`audio\dsp\agc_rrrf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L480) — Вывести свойства объекта: RSSI, ширину полосы петли, состояние фиксации и шумоподавления.
- [`audio\dsp\agc_rrrf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L481) — Сбросить оценки усиления и уровня сигнала, фиксацию и шумоподавитель; выключенный шумоподавитель остаётся выключенным, включённый переходит в `LIQUID_AGC_SQUELCH_ENABLED`.
- [`audio\dsp\agc_rrrf_set_bandwidth`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L482) — Задать ширину полосы фильтра петли, определяющую время нарастания и восстановления.
- [`audio\dsp\agc_rrrf_set_gain`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L483) — Задать внутреннее линейное усиление автоматической регулировки.
- [`audio\dsp\agc_rrrf_set_rssi`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L484) — Задать оценку RSSI входного сигнала в децибелах.
- [`audio\dsp\agc_rrrf_set_scale`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L485) — Задать линейный масштаб выходного сигнала автоматической регулировки усиления.
- [`audio\dsp\agc_rrrf_set_signal_level`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L486) — Задать явную линейную оценку уровня входного сигнала для автоматической регулировки усиления.
- [`audio\dsp\agc_rrrf_squelch_disable`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L487)
- [`audio\dsp\agc_rrrf_squelch_enable`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L488)
- [`audio\dsp\agc_rrrf_squelch_get_status`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L489) — Получить состояние шумоподавителя, например `LIQUID_AGC_SQUELCH_TIMEOUT`.
- [`audio\dsp\agc_rrrf_squelch_get_threshold`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L490) — Получить порог шумоподавителя в децибелах.
- [`audio\dsp\agc_rrrf_squelch_get_timeout`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L491) — Получить время ожидания шумоподавителя в отсчётах.
- [`audio\dsp\agc_rrrf_squelch_is_enabled`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L492)
- [`audio\dsp\agc_rrrf_squelch_set_threshold`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L493) — Задать порог включения и выключения шумоподавителя.
- [`audio\dsp\agc_rrrf_squelch_set_timeout`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L494) — Задать время ожидания перед включением шумоподавителя.
- [`audio\dsp\agc_rrrf_unlock`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L495) — Снять фиксацию автоматической регулировки усиления и возобновить коррекцию амплитуды.
- [`audio\dsp\compress_cf_mulaw`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L669)
- [`audio\dsp\compress_mulaw`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L670)
- [`audio\dsp\expand_cf_mulaw`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L886)
- [`audio\dsp\expand_mulaw`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L887)
- [`audio\dsp\poly_expandbinomial`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2168) — Разложить `(1+x)^n` по степеням `x`.
- [`audio\dsp\poly_expandbinomial_pm`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2169) — Разложить `(1+x)^m (1-x)^k` по степеням `x`.
- [`audio\dsp\poly_expandroots`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2170)
- [`audio\dsp\poly_expandroots2`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2171)
- [`audio\dsp\polyc_expandbinomial`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2182) — Разложить `(1+x)^n` по степеням `x`.
- [`audio\dsp\polyc_expandbinomial_pm`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2183) — Разложить `(1+x)^m (1-x)^k` по степеням `x`.
- [`audio\dsp\polyc_expandroots`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2184)
- [`audio\dsp\polyc_expandroots2`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2185)
- [`audio\dsp\polycf_expandbinomial`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2196) — Разложить `(1+x)^n` по степеням `x`.
- [`audio\dsp\polycf_expandbinomial_pm`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2197) — Разложить `(1+x)^m (1-x)^k` по степеням `x`.
- [`audio\dsp\polycf_expandroots`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2198)
- [`audio\dsp\polycf_expandroots2`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2199)
- [`audio\dsp\polyf_expandbinomial`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2210) — Разложить `(1+x)^n` по степеням `x`.
- [`audio\dsp\polyf_expandbinomial_pm`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2211) — Разложить `(1+x)^m (1-x)^k` по степеням `x`.
- [`audio\dsp\polyf_expandroots`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2212)
- [`audio\dsp\polyf_expandroots2`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2213)
- [`audio\dsp\smatrixb_print_expanded`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2542) — Вывести разреженную матрицу в развёрнутом виде в `stdout`.
- [`audio\dsp\smatrixf_print_expanded`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2559) — Вывести разреженную матрицу в развёрнутом виде в `stdout`.
- [`audio\dsp\smatrixi_print_expanded`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2575) — Вывести разреженную матрицу в развёрнутом виде в `stdout`.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
