# Числовые и специальные функции

Числовые и специальные функции — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Числовые методы вычисляют специальные функции, полиномы и вспомогательные величины для обработки сигналов. Они принимают явные аргументы; коэффициенты и пределы допустимых значений относятся к конкретной функции.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L5157) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-numeric"></a>
## Числовые и специальные функции


<a id="family-dsp-special"></a>
### Специальные функции

| Аргументы | Назначение и использование |
| --- | --- |
| `_z`, `_alpha`, `_beta`, `_nu`, `_n` | Аргумент и параметры порядка специальных функций: Gamma, Bessel и связанных функций. |
| `_q`, `q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_level`, `_callback`, `_context`, `_config`, `_fid` | Настройки журнала: порог сообщений, callback с пользовательскими данными, конфигурация или выходной поток. |
| `_i`, `_wlen` | Индекс и длина окна для вспомогательных оконных функций. |

- [`audio\dsp\liquid_lnbesselif`](../../docs/core_catalog/bindings/audio.lm2#L47292) — Вычислить логарифм модифицированной функции Bessel первого рода `ln(I_v(z))`.
- [`audio\dsp\liquid_besseljf`](../../docs/core_catalog/bindings/audio.lm2#L47222)
- [`audio\dsp\liquid_besselj0f`](../../docs/core_catalog/bindings/audio.lm2#L47221)
- [`audio\dsp\liquid_besselif`](../../docs/core_catalog/bindings/audio.lm2#L47220)
- [`audio\dsp\liquid_besseli0f`](../../docs/core_catalog/bindings/audio.lm2#L47219)
- [`audio\dsp\liquid_MarcumQ1f`](../../docs/core_catalog/bindings/audio.lm2#L47210)
- [`audio\dsp\liquid_MarcumQf`](../../docs/core_catalog/bindings/audio.lm2#L47211)
- [`audio\dsp\liquid_Qf`](../../docs/core_catalog/bindings/audio.lm2#L47212)
- [`audio\dsp\liquid_gammaf`](../../docs/core_catalog/bindings/audio.lm2#L47268)
- [`audio\dsp\liquid_invgauss`](../../docs/core_catalog/bindings/audio.lm2#L47280) — Вычислить n-мерную обратную гауссовскую целевую функцию с минимумом при `_v = {0,0,0,…}`.
- [`audio\dsp\liquid_lngammaf`](../../docs/core_catalog/bindings/audio.lm2#L47293)
- [`audio\dsp\liquid_lnlowergammaf`](../../docs/core_catalog/bindings/audio.lm2#L47294) — Вычислить логарифм нижней неполной гамма-функции `ln(gamma(z,alpha))`.
- [`audio\dsp\liquid_lnuppergammaf`](../../docs/core_catalog/bindings/audio.lm2#L47295) — Вычислить логарифм верхней неполной гамма-функции `ln(Gamma(z,alpha))`.
- [`audio\dsp\liquid_log`](../../docs/core_catalog/bindings/audio.lm2#L47296) — Добавить сообщение в журнал.
- [`audio\dsp\liquid_logger_add_callback`](../../docs/core_catalog/bindings/audio.lm2#L47297) — Добавить callback с контекстом.
- [`audio\dsp\liquid_logger_add_file`](../../docs/core_catalog/bindings/audio.lm2#L47298) — Добавить файл для записи журнала; `liquid_logger_close_file` прекращает запись в него.
- [`audio\dsp\liquid_logger_add_filename`](../../docs/core_catalog/bindings/audio.lm2#L47299) — Открыть файл для дополнения журнала и вернуть указатель или `NULL` при ошибке; `liquid_logger_close_file` прекращает запись.
- [`audio\dsp\liquid_logger_close_file`](../../docs/core_catalog/bindings/audio.lm2#L47300) — Закрыть файл и удалить его из списка callback.
- [`audio\dsp\liquid_logger_create`](../../docs/core_catalog/bindings/audio.lm2#L47301) — Создать журнал с параметрами по умолчанию.
- [`audio\dsp\liquid_logger_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47302) — Удалить журнал и освободить всю внутреннюю память.
- [`audio\dsp\liquid_logger_get_config`](../../docs/core_catalog/bindings/audio.lm2#L47303)
- [`audio\dsp\liquid_logger_get_level`](../../docs/core_catalog/bindings/audio.lm2#L47304) — Получить уровень сообщений основного вывода журнала.
- [`audio\dsp\liquid_logger_get_num_callbacks`](../../docs/core_catalog/bindings/audio.lm2#L47305) — Получить текущее число callback.
- [`audio\dsp\liquid_logger_get_num_debug`](../../docs/core_catalog/bindings/audio.lm2#L47306) — Получить число сообщений журнала уровня `debug`.
- [`audio\dsp\liquid_logger_get_num_error`](../../docs/core_catalog/bindings/audio.lm2#L47307) — Получить число сообщений журнала уровня `error`.
- [`audio\dsp\liquid_logger_get_num_events`](../../docs/core_catalog/bindings/audio.lm2#L47308) — Получить общее число событий журнала.
- [`audio\dsp\liquid_logger_get_num_fatal`](../../docs/core_catalog/bindings/audio.lm2#L47309) — Получить число сообщений журнала уровня `fatal`.
- [`audio\dsp\liquid_logger_get_num_info`](../../docs/core_catalog/bindings/audio.lm2#L47310) — Получить число сообщений журнала уровня `info`.
- [`audio\dsp\liquid_logger_get_num_trace`](../../docs/core_catalog/bindings/audio.lm2#L47311) — Получить число сообщений журнала уровня `trace`.
- [`audio\dsp\liquid_logger_get_num_warn`](../../docs/core_catalog/bindings/audio.lm2#L47312) — Получить число сообщений журнала уровня `warning`.
- [`audio\dsp\liquid_logger_print`](../../docs/core_catalog/bindings/audio.lm2#L47313) — Вывести сведения о журнале в `stdout`.
- [`audio\dsp\liquid_logger_reset`](../../docs/core_catalog/bindings/audio.lm2#L47314) — Сбросить счётчики и уровень журнала, удалить callback.
- [`audio\dsp\liquid_logger_set_config`](../../docs/core_catalog/bindings/audio.lm2#L47315) — Задать конфигурацию отображения выходных данных.
- [`audio\dsp\liquid_logger_set_config_str`](../../docs/core_catalog/bindings/audio.lm2#L47316) — Настроить объект журналирования по строке.
- [`audio\dsp\liquid_logger_set_level`](../../docs/core_catalog/bindings/audio.lm2#L47317)
- [`audio\dsp\liquid_logger_set_lock`](../../docs/core_catalog/bindings/audio.lm2#L47318) — Задать функцию блокировки с контекстом.
- [`audio\dsp\liquid_lowergammaf`](../../docs/core_catalog/bindings/audio.lm2#L47319)
- [`audio\dsp\liquid_triangular`](../../docs/core_catalog/bindings/audio.lm2#L47368)
- [`audio\dsp\liquid_uppergammaf`](../../docs/core_catalog/bindings/audio.lm2#L47375)
- [`audio\dsp\sincf`](../../docs/core_catalog/bindings/audio.lm2#L48116) — Вычислить `sin(πx)/(πx)`.
- [`audio\dsp\triangular`](../../docs/core_catalog/bindings/audio.lm2#L48391)


<a id="family-dsp-phase"></a>
### Фаза, масштаб и единицы

| Аргументы | Назначение и использование |
| --- | --- |
| `_theta`, `_n` | Массив из `_n` фаз в радианах; `unwrap` изменяет его на месте, устраняя скачки на 2π. |
| `_v`, `_val`, `_unit`, `_scale` | Число для представления с масштабным множителем; `_unit`/`_scale` получают выбранную единицу и масштаб. |

- [`audio\dsp\liquid_convert_units`](../../docs/core_catalog/bindings/audio.lm2#L47227) — Преобразовать значение к метрическому масштабу и вернуть приставку единицы: `0.01397` становится `13.97 m`.
- [`audio\dsp\liquid_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L47271) — Получить масштаб константы, в том числе для графиков.
- [`audio\dsp\liquid_unwrap_phase`](../../docs/core_catalog/bindings/audio.lm2#L47373) — Развернуть фазу массива базовым методом.
- [`audio\dsp\liquid_unwrap_phase2`](../../docs/core_catalog/bindings/audio.lm2#L47374) — Развернуть фазу массива расширенным методом.


<a id="family-dsp-integer"></a>
### Целочисленные вспомогательные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `_n`, `_p`, `_q`, `_base`, `_exp`, `_k`, `_x` | Целые аргументы факторизации, модульной степени, проверки простоты или битовой операции. |
| `_factors`, `_num_factors` | Массив найденных множителей и место для их количества. |

- [`audio\dsp\liquid_factor`](../../docs/core_catalog/bindings/audio.lm2#L47238) — Разложить число на простые множители.
- [`audio\dsp\liquid_factorialf`](../../docs/core_catalog/bindings/audio.lm2#L47239)
- [`audio\dsp\liquid_gcd`](../../docs/core_catalog/bindings/audio.lm2#L47269) — Вычислить наибольший общий делитель целых `p` и `q`.
- [`audio\dsp\liquid_is_prime`](../../docs/core_catalog/bindings/audio.lm2#L47281) — Проверить, является ли число простым.
- [`audio\dsp\liquid_modpow`](../../docs/core_catalog/bindings/audio.lm2#L47328) — Вычислить `c = base^exp mod n`.
- [`audio\dsp\liquid_nchoosek`](../../docs/core_catalog/bindings/audio.lm2#L47331)
- [`audio\dsp\liquid_nextpow2`](../../docs/core_catalog/bindings/audio.lm2#L47332) — Получить показатель ближайшей сверху степени двойки: `ceil(log2(_x))`.
- [`audio\dsp\liquid_primitive_root`](../../docs/core_catalog/bindings/audio.lm2#L47336) — Найти наименьший первообразный корень по модулю `_n`.
- [`audio\dsp\liquid_primitive_root_prime`](../../docs/core_catalog/bindings/audio.lm2#L47337) — Найти наименьший первообразный корень по модулю простого `_n`.
- [`audio\dsp\liquid_totient`](../../docs/core_catalog/bindings/audio.lm2#L47367) — Вычислить функцию Эйлера.
- [`audio\dsp\liquid_unique_factor`](../../docs/core_catalog/bindings/audio.lm2#L47369) — Получить различные простые множители числа.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
