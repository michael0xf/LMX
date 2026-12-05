# Числовые и специальные функции

Числовые и специальные функции — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Группа: `audio\dsp`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | [Каталог](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx) |

<a id="purpose-numeric"></a>
## Числовые и специальные функции

- [`audio\dsp\liquid_MarcumQ1f`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1603)
- [`audio\dsp\liquid_MarcumQf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1604)
- [`audio\dsp\liquid_Qf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1605)
- [`audio\dsp\liquid_convert_units`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1620) — Преобразовать значение к метрическому масштабу и вернуть приставку единицы: `0.01397` становится `13.97 m`.
- [`audio\dsp\liquid_factor`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1633) — Разложить число на простые множители.
- [`audio\dsp\liquid_factorialf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1634)
- [`audio\dsp\liquid_gammaf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1663)
- [`audio\dsp\liquid_gcd`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1664) — Вычислить наибольший общий делитель целых `p` и `q`.
- [`audio\dsp\liquid_get_scale`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1666) — Получить масштаб константы, в том числе для графиков.
- [`audio\dsp\liquid_invgauss`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1675) — Вычислить n-мерную обратную гауссовскую целевую функцию с минимумом при `_v = {0,0,0,…}`.
- [`audio\dsp\liquid_is_prime`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1676) — Проверить, является ли число простым.
- [`audio\dsp\liquid_lngammaf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1688)
- [`audio\dsp\liquid_lnlowergammaf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1689) — Вычислить логарифм нижней неполной гамма-функции `ln(gamma(z,alpha))`.
- [`audio\dsp\liquid_lnuppergammaf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1690) — Вычислить логарифм верхней неполной гамма-функции `ln(Gamma(z,alpha))`.
- [`audio\dsp\liquid_log`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1692) — Добавить сообщение в журнал.
- [`audio\dsp\liquid_logger_add_callback`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1700) — Добавить callback с контекстом.
- [`audio\dsp\liquid_logger_add_file`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1701) — Добавить файл для записи журнала; `liquid_logger_close_file` прекращает запись в него.
- [`audio\dsp\liquid_logger_add_filename`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1702) — Открыть файл для дополнения журнала и вернуть указатель или `NULL` при ошибке; `liquid_logger_close_file` прекращает запись.
- [`audio\dsp\liquid_logger_close_file`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1703) — Закрыть файл и удалить его из списка callback.
- [`audio\dsp\liquid_logger_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1704) — Создать журнал с параметрами по умолчанию.
- [`audio\dsp\liquid_logger_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1705) — Удалить журнал и освободить всю внутреннюю память.
- [`audio\dsp\liquid_logger_get_config`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1706)
- [`audio\dsp\liquid_logger_get_level`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1707) — Получить уровень сообщений основного вывода журнала.
- [`audio\dsp\liquid_logger_get_num_callbacks`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1708) — Получить текущее число callback.
- [`audio\dsp\liquid_logger_get_num_debug`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1709) — Получить число сообщений журнала уровня `debug`.
- [`audio\dsp\liquid_logger_get_num_error`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1710) — Получить число сообщений журнала уровня `error`.
- [`audio\dsp\liquid_logger_get_num_events`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1711) — Получить общее число событий журнала.
- [`audio\dsp\liquid_logger_get_num_fatal`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1712) — Получить число сообщений журнала уровня `fatal`.
- [`audio\dsp\liquid_logger_get_num_info`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1713) — Получить число сообщений журнала уровня `info`.
- [`audio\dsp\liquid_logger_get_num_trace`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1714) — Получить число сообщений журнала уровня `trace`.
- [`audio\dsp\liquid_logger_get_num_warn`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1715) — Получить число сообщений журнала уровня `warning`.
- [`audio\dsp\liquid_logger_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1716) — Вывести сведения о журнале в `stdout`.
- [`audio\dsp\liquid_logger_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1717) — Сбросить счётчики и уровень журнала, удалить callback.
- [`audio\dsp\liquid_logger_set_config`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1718) — Задать конфигурацию отображения выходных данных.
- [`audio\dsp\liquid_logger_set_config_str`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1719) — Настроить объект журналирования по строке.
- [`audio\dsp\liquid_logger_set_level`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1720)
- [`audio\dsp\liquid_logger_set_lock`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1721) — Задать функцию блокировки с контекстом.
- [`audio\dsp\liquid_lowergammaf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1722)
- [`audio\dsp\liquid_modpow`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1731) — Вычислить `c = base^exp mod n`.
- [`audio\dsp\liquid_nchoosek`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1734)
- [`audio\dsp\liquid_nextpow2`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1735) — Получить показатель ближайшей сверху степени двойки: `ceil(log2(_x))`.
- [`audio\dsp\liquid_primitive_root`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1739) — Найти наименьший первообразный корень по модулю `_n`.
- [`audio\dsp\liquid_primitive_root_prime`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1740) — Найти наименьший первообразный корень по модулю простого `_n`.
- [`audio\dsp\liquid_totient`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1770) — Вычислить функцию Эйлера.
- [`audio\dsp\liquid_triangular`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1771)
- [`audio\dsp\liquid_unique_factor`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1772) — Получить различные простые множители числа.
- [`audio\dsp\liquid_unwrap_phase`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1776) — Развернуть фазу массива базовым методом.
- [`audio\dsp\liquid_unwrap_phase2`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1777) — Развернуть фазу массива расширенным методом.
- [`audio\dsp\liquid_uppergammaf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1778)
- [`audio\dsp\sincf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2529) — Вычислить `sin(πx)/(πx)`.
- [`audio\dsp\triangular`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2804)

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
