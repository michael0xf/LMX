# Числовые и специальные функции

Числовые и специальные функции — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Группа: `audio\dsp`.

Числовые методы вычисляют специальные функции, полиномы и вспомогательные величины для обработки сигналов. Они принимают явные аргументы; коэффициенты и пределы допустимых значений относятся к конкретной функции.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-numeric"></a>
## Числовые и специальные функции


<a id="family-dsp-special"></a>
### Специальные функции

- `audio\dsp\liquid_lnbesselif` — Вычислить логарифм модифицированной функции Bessel первого рода `ln(I_v(z))`.
- `audio\dsp\liquid_besseljf`
- `audio\dsp\liquid_besselj0f`
- `audio\dsp\liquid_besselif`
- `audio\dsp\liquid_besseli0f`
- `audio\dsp\liquid_MarcumQ1f`
- `audio\dsp\liquid_MarcumQf`
- `audio\dsp\liquid_Qf`
- `audio\dsp\liquid_gammaf`
- `audio\dsp\liquid_invgauss` — Вычислить n-мерную обратную гауссовскую целевую функцию с минимумом при `_v = {0,0,0,…}`.
- `audio\dsp\liquid_lngammaf`
- `audio\dsp\liquid_lnlowergammaf` — Вычислить логарифм нижней неполной гамма-функции `ln(gamma(z,alpha))`.
- `audio\dsp\liquid_lnuppergammaf` — Вычислить логарифм верхней неполной гамма-функции `ln(Gamma(z,alpha))`.
- `audio\dsp\liquid_log` — Добавить сообщение в журнал.
- `audio\dsp\liquid_logger_add_callback` — Добавить callback с контекстом.
- `audio\dsp\liquid_logger_add_file` — Добавить файл для записи журнала; `liquid_logger_close_file` прекращает запись в него.
- `audio\dsp\liquid_logger_add_filename` — Открыть файл для дополнения журнала и вернуть указатель или `NULL` при ошибке; `liquid_logger_close_file` прекращает запись.
- `audio\dsp\liquid_logger_close_file` — Закрыть файл и удалить его из списка callback.
- `audio\dsp\liquid_logger_create` — Создать журнал с параметрами по умолчанию.
- `audio\dsp\liquid_logger_destroy` — Удалить журнал и освободить всю внутреннюю память.
- `audio\dsp\liquid_logger_get_config`
- `audio\dsp\liquid_logger_get_level` — Получить уровень сообщений основного вывода журнала.
- `audio\dsp\liquid_logger_get_num_callbacks` — Получить текущее число callback.
- `audio\dsp\liquid_logger_get_num_debug` — Получить число сообщений журнала уровня `debug`.
- `audio\dsp\liquid_logger_get_num_error` — Получить число сообщений журнала уровня `error`.
- `audio\dsp\liquid_logger_get_num_events` — Получить общее число событий журнала.
- `audio\dsp\liquid_logger_get_num_fatal` — Получить число сообщений журнала уровня `fatal`.
- `audio\dsp\liquid_logger_get_num_info` — Получить число сообщений журнала уровня `info`.
- `audio\dsp\liquid_logger_get_num_trace` — Получить число сообщений журнала уровня `trace`.
- `audio\dsp\liquid_logger_get_num_warn` — Получить число сообщений журнала уровня `warning`.
- `audio\dsp\liquid_logger_print` — Вывести сведения о журнале в `stdout`.
- `audio\dsp\liquid_logger_reset` — Сбросить счётчики и уровень журнала, удалить callback.
- `audio\dsp\liquid_logger_set_config` — Задать конфигурацию отображения выходных данных.
- `audio\dsp\liquid_logger_set_config_str` — Настроить объект журналирования по строке.
- `audio\dsp\liquid_logger_set_level`
- `audio\dsp\liquid_logger_set_lock` — Задать функцию блокировки с контекстом.
- `audio\dsp\liquid_lowergammaf`
- `audio\dsp\liquid_triangular`
- `audio\dsp\liquid_uppergammaf`
- `audio\dsp\sincf` — Вычислить `sin(πx)/(πx)`.
- `audio\dsp\triangular`


<a id="family-dsp-phase"></a>
### Фаза, масштаб и единицы

- `audio\dsp\liquid_convert_units` — Преобразовать значение к метрическому масштабу и вернуть приставку единицы: `0.01397` становится `13.97 m`.
- `audio\dsp\liquid_get_scale` — Получить масштаб константы, в том числе для графиков.
- `audio\dsp\liquid_unwrap_phase` — Развернуть фазу массива базовым методом.
- `audio\dsp\liquid_unwrap_phase2` — Развернуть фазу массива расширенным методом.


<a id="family-dsp-integer"></a>
### Целочисленные вспомогательные операции

- `audio\dsp\liquid_factor` — Разложить число на простые множители.
- `audio\dsp\liquid_factorialf`
- `audio\dsp\liquid_gcd` — Вычислить наибольший общий делитель целых `p` и `q`.
- `audio\dsp\liquid_is_prime` — Проверить, является ли число простым.
- `audio\dsp\liquid_modpow` — Вычислить `c = base^exp mod n`.
- `audio\dsp\liquid_nchoosek`
- `audio\dsp\liquid_nextpow2` — Получить показатель ближайшей сверху степени двойки: `ceil(log2(_x))`.
- `audio\dsp\liquid_primitive_root` — Найти наименьший первообразный корень по модулю `_n`.
- `audio\dsp\liquid_primitive_root_prime` — Найти наименьший первообразный корень по модулю простого `_n`.
- `audio\dsp\liquid_totient` — Вычислить функцию Эйлера.
- `audio\dsp\liquid_unique_factor` — Получить различные простые множители числа.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
