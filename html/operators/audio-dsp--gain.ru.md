# Усиление и автоматическая регулировка

Усиление и автоматическая регулировка — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

AGC оценивает уровень входного сигнала и изменяет усиление. Сначала задайте параметры реакции, затем передавайте отсчёты или блоки. Оценки уровня, состояние squelch и текущее усиление можно читать из того же объекта.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L4636) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-gain"></a>
## Усиление и автоматическая регулировка


<a id="family-dsp-agc"></a>
### Автоматическая регулировка усиления

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Входные `_x` и выходные `_y` отсчёты; блочные формы обрабатывают `_n` элементов. |
| `_bt` | Постоянная bandwidth–time контура регулирования. |
| `_gain`, `_scale`, `_x2` | Линейное усиление, масштаб выхода и оценка уровня входа. |
| `_rssi`, `_thresh` | RSSI и порог squelch в dB. |
| `_timeout` | Число отсчётов до срабатывания timeout squelch. |

- [`audio\dsp\agc_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L15304) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\agc_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L14817) — Создать объект автоматической регулировки усиления.
- [`audio\dsp\agc_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15309) — Удалить объект и освободить всю внутреннюю память.
- [`audio\dsp\agc_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L7325) — Применить автоматическую регулировку усиления к одному отсчёту.
- [`audio\dsp\agc_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9276) — Применить автоматическую регулировку усиления к блоку `_x` и записать результат в массив `_y` той же длины.
- [`audio\dsp\agc_crcf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L15314) — Получить ширину полосы фильтра петли автоматической регулировки усиления.
- [`audio\dsp\agc_crcf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L15319) — Получить текущее линейное усиление входного сигнала.
- [`audio\dsp\agc_crcf_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L15324)
- [`audio\dsp\agc_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15329) — Получить линейный масштаб каждого выходного отсчёта.
- [`audio\dsp\agc_crcf_get_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L15334) — Получить оценку энергии входного сигнала относительно единицы.
- [`audio\dsp\agc_crcf_init`](../../docs/core_catalog/bindings/audio.lm2#L9901) — Оценить уровень сигнала и инициализировать усиление по входному массиву.
- [`audio\dsp\agc_crcf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L15339) — Получить состояние фиксации автоматической регулировки усиления.
- [`audio\dsp\agc_crcf_lock`](../../docs/core_catalog/bindings/audio.lm2#L15344)
- [`audio\dsp\agc_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L15349) — Вывести свойства объекта: RSSI, ширину полосы петли, состояние фиксации и шумоподавления.
- [`audio\dsp\agc_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L15354) — Сбросить оценки усиления и уровня сигнала, фиксацию и шумоподавитель; выключенный шумоподавитель остаётся выключенным, включённый переходит в `LIQUID_AGC_SQUELCH_ENABLED`.
- [`audio\dsp\agc_crcf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L5694) — Задать ширину полосы фильтра петли, определяющую время нарастания и восстановления.
- [`audio\dsp\agc_crcf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L6058) — Задать внутреннее линейное усиление автоматической регулировки.
- [`audio\dsp\agc_crcf_set_rssi`](../../docs/core_catalog/bindings/audio.lm2#L6246) — Задать оценку RSSI входного сигнала в децибелах.
- [`audio\dsp\agc_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L6262) — Задать линейный масштаб выходного сигнала автоматической регулировки усиления.
- [`audio\dsp\agc_crcf_set_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L6535) — Задать явную линейную оценку уровня входного сигнала для автоматической регулировки усиления.
- [`audio\dsp\agc_crcf_squelch_disable`](../../docs/core_catalog/bindings/audio.lm2#L15359)
- [`audio\dsp\agc_crcf_squelch_enable`](../../docs/core_catalog/bindings/audio.lm2#L15364)
- [`audio\dsp\agc_crcf_squelch_get_status`](../../docs/core_catalog/bindings/audio.lm2#L15369) — Получить состояние шумоподавителя, например `LIQUID_AGC_SQUELCH_TIMEOUT`.
- [`audio\dsp\agc_crcf_squelch_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L15374) — Получить порог шумоподавителя в децибелах.
- [`audio\dsp\agc_crcf_squelch_get_timeout`](../../docs/core_catalog/bindings/audio.lm2#L15379) — Получить время ожидания шумоподавителя в отсчётах.
- [`audio\dsp\agc_crcf_squelch_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L15384)
- [`audio\dsp\agc_crcf_squelch_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L6400) — Задать порог включения и выключения шумоподавителя.
- [`audio\dsp\agc_crcf_squelch_set_timeout`](../../docs/core_catalog/bindings/audio.lm2#L10285) — Задать время ожидания перед включением шумоподавителя.
- [`audio\dsp\agc_crcf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L15389) — Снять фиксацию автоматической регулировки усиления и возобновить коррекцию амплитуды.
- [`audio\dsp\agc_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L15394) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\agc_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L14822) — Создать объект автоматической регулировки усиления.
- [`audio\dsp\agc_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15399) — Удалить объект и освободить всю внутреннюю память.
- [`audio\dsp\agc_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L6773) — Применить автоматическую регулировку усиления к одному отсчёту.
- [`audio\dsp\agc_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L8680) — Применить автоматическую регулировку усиления к блоку `_x` и записать результат в массив `_y` той же длины.
- [`audio\dsp\agc_rrrf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L15404) — Получить ширину полосы фильтра петли автоматической регулировки усиления.
- [`audio\dsp\agc_rrrf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L15409) — Получить текущее линейное усиление входного сигнала.
- [`audio\dsp\agc_rrrf_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L15414)
- [`audio\dsp\agc_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15419) — Получить линейный масштаб каждого выходного отсчёта.
- [`audio\dsp\agc_rrrf_get_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L15424) — Получить оценку энергии входного сигнала относительно единицы.
- [`audio\dsp\agc_rrrf_init`](../../docs/core_catalog/bindings/audio.lm2#L8908) — Оценить уровень сигнала и инициализировать усиление по входному массиву.
- [`audio\dsp\agc_rrrf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L15429) — Получить состояние фиксации автоматической регулировки усиления.
- [`audio\dsp\agc_rrrf_lock`](../../docs/core_catalog/bindings/audio.lm2#L15434)
- [`audio\dsp\agc_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L15439) — Вывести свойства объекта: RSSI, ширину полосы петли, состояние фиксации и шумоподавления.
- [`audio\dsp\agc_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L15444) — Сбросить оценки усиления и уровня сигнала, фиксацию и шумоподавитель; выключенный шумоподавитель остаётся выключенным, включённый переходит в `LIQUID_AGC_SQUELCH_ENABLED`.
- [`audio\dsp\agc_rrrf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L5699) — Задать ширину полосы фильтра петли, определяющую время нарастания и восстановления.
- [`audio\dsp\agc_rrrf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L6063) — Задать внутреннее линейное усиление автоматической регулировки.
- [`audio\dsp\agc_rrrf_set_rssi`](../../docs/core_catalog/bindings/audio.lm2#L6251) — Задать оценку RSSI входного сигнала в децибелах.
- [`audio\dsp\agc_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L6267) — Задать линейный масштаб выходного сигнала автоматической регулировки усиления.
- [`audio\dsp\agc_rrrf_set_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L6540) — Задать явную линейную оценку уровня входного сигнала для автоматической регулировки усиления.
- [`audio\dsp\agc_rrrf_squelch_disable`](../../docs/core_catalog/bindings/audio.lm2#L15449)
- [`audio\dsp\agc_rrrf_squelch_enable`](../../docs/core_catalog/bindings/audio.lm2#L15454)
- [`audio\dsp\agc_rrrf_squelch_get_status`](../../docs/core_catalog/bindings/audio.lm2#L15459) — Получить состояние шумоподавителя, например `LIQUID_AGC_SQUELCH_TIMEOUT`.
- [`audio\dsp\agc_rrrf_squelch_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L15464) — Получить порог шумоподавителя в децибелах.
- [`audio\dsp\agc_rrrf_squelch_get_timeout`](../../docs/core_catalog/bindings/audio.lm2#L15469) — Получить время ожидания шумоподавителя в отсчётах.
- [`audio\dsp\agc_rrrf_squelch_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L15474)
- [`audio\dsp\agc_rrrf_squelch_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L6405) — Задать порог включения и выключения шумоподавителя.
- [`audio\dsp\agc_rrrf_squelch_set_timeout`](../../docs/core_catalog/bindings/audio.lm2#L10290) — Задать время ожидания перед включением шумоподавителя.
- [`audio\dsp\agc_rrrf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L15479) — Снять фиксацию автоматической регулировки усиления и возобновить коррекцию амплитуды.


<a id="family-dsp-compand"></a>
### Компрессия и экспандирование μ-law

| Аргументы | Назначение и использование |
| --- | --- |
| `_x`, `_y` | Входное значение и место для комплексного результата; вещественные формы возвращают результат значением. |
| `_mu` | Параметр μ compander: определяет нелинейность компрессии/экспандирования. |

- [`audio\dsp\compress_cf_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L6972)
- [`audio\dsp\compress_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L4993)
- [`audio\dsp\expand_cf_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L6984)
- [`audio\dsp\expand_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L4998)


<a id="family-dsp-polynomial"></a>
### Полиномы

| Аргументы | Назначение и использование |
| --- | --- |
| `_n`, `_m`, `_k` | Число множителей при построении полинома. Для `(1+x)^_m(1−x)^_k` степень равна `_m+_k`. |
| `_r`, `_a`, `_b` | Корни либо коэффициенты множителей `x×_b[i]−_a[i]`. |
| `_p` | Выходные коэффициенты по возрастанию степени; их на один больше степени полинома. |

- [`audio\dsp\poly_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L13954) — Разложить `(1+x)^n` по степеням `x`.
- [`audio\dsp\poly_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L14568) — Разложить `(1+x)^m (1-x)^k` по степеням `x`.
- [`audio\dsp\poly_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L11566)
- [`audio\dsp\poly_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L11184)
- [`audio\dsp\polyc_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L14121) — Разложить `(1+x)^n` по степеням `x`.
- [`audio\dsp\polyc_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L14668) — Разложить `(1+x)^m (1-x)^k` по степеням `x`.
- [`audio\dsp\polyc_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L13085)
- [`audio\dsp\polyc_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L12571)
- [`audio\dsp\polycf_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L14126) — Разложить `(1+x)^n` по степеням `x`.
- [`audio\dsp\polycf_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L14673) — Разложить `(1+x)^m (1-x)^k` по степеням `x`.
- [`audio\dsp\polycf_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L13090)
- [`audio\dsp\polycf_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L12576)
- [`audio\dsp\polyf_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L13959) — Разложить `(1+x)^n` по степеням `x`.
- [`audio\dsp\polyf_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L14573) — Разложить `(1+x)^m (1-x)^k` по степеням `x`.
- [`audio\dsp\polyf_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L11571)
- [`audio\dsp\polyf_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L11189)


<a id="family-dsp-smatrix"></a>
### Разреженные матрицы

**Аргументы:** `_q` — Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние.

- [`audio\dsp\smatrixb_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L18844) — Вывести разреженную матрицу в развёрнутом виде в `stdout`.
- [`audio\dsp\smatrixf_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L18874) — Вывести разреженную матрицу в развёрнутом виде в `stdout`.
- [`audio\dsp\smatrixi_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L18904) — Вывести разреженную матрицу в развёрнутом виде в `stdout`.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
