# Числовые и специальные функции

Числовые и специальные функции — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Числовые методы вычисляют специальные функции, полиномы и вспомогательные величины для обработки сигналов. Они принимают явные аргументы; коэффициенты и пределы допустимых значений относятся к конкретной функции.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L4636) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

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

- [`audio\dsp\liquid_lnbesselif`](../../docs/core_catalog/bindings/audio.lm2#L4780) — Вычислить логарифм модифицированной функции Bessel первого рода `ln(I_v(z))`.
- [`audio\dsp\liquid_besseljf`](../../docs/core_catalog/bindings/audio.lm2#L4775)
- [`audio\dsp\liquid_besselj0f`](../../docs/core_catalog/bindings/audio.lm2#L5018)
- [`audio\dsp\liquid_besselif`](../../docs/core_catalog/bindings/audio.lm2#L4770)
- [`audio\dsp\liquid_besseli0f`](../../docs/core_catalog/bindings/audio.lm2#L5013)
- [`audio\dsp\liquid_MarcumQ1f`](../../docs/core_catalog/bindings/audio.lm2#L4685)
- [`audio\dsp\liquid_MarcumQf`](../../docs/core_catalog/bindings/audio.lm2#L5209)
- [`audio\dsp\liquid_Qf`](../../docs/core_catalog/bindings/audio.lm2#L5008)
- [`audio\dsp\liquid_gammaf`](../../docs/core_catalog/bindings/audio.lm2#L5023)
- [`audio\dsp\liquid_invgauss`](../../docs/core_catalog/bindings/audio.lm2#L11064) — Вычислить n-мерную обратную гауссовскую целевую функцию с минимумом при `_v = {0,0,0,…}`.
- [`audio\dsp\liquid_lngammaf`](../../docs/core_catalog/bindings/audio.lm2#L5028)
- [`audio\dsp\liquid_lnlowergammaf`](../../docs/core_catalog/bindings/audio.lm2#L5039) — Вычислить логарифм нижней неполной гамма-функции `ln(gamma(z,alpha))`.
- [`audio\dsp\liquid_lnuppergammaf`](../../docs/core_catalog/bindings/audio.lm2#L5044) — Вычислить логарифм верхней неполной гамма-функции `ln(Gamma(z,alpha))`.
- [`audio\dsp\liquid_log`](../../docs/core_catalog/bindings/audio.lm2#L7197) — Добавить сообщение в журнал.
- [`audio\dsp\liquid_logger_add_callback`](../../docs/core_catalog/bindings/audio.lm2#L7280) — Добавить callback с контекстом.
- [`audio\dsp\liquid_logger_add_file`](../../docs/core_catalog/bindings/audio.lm2#L8227) — Добавить файл для записи журнала; `liquid_logger_close_file` прекращает запись в него.
- [`audio\dsp\liquid_logger_add_filename`](../../docs/core_catalog/bindings/audio.lm2#L8239) — Открыть файл для дополнения журнала и вернуть указатель или `NULL` при ошибке; `liquid_logger_close_file` прекращает запись.
- [`audio\dsp\liquid_logger_close_file`](../../docs/core_catalog/bindings/audio.lm2#L7790) — Закрыть файл и удалить его из списка callback.
- [`audio\dsp\liquid_logger_create`](../../docs/core_catalog/bindings/audio.lm2#L14902) — Создать журнал с параметрами по умолчанию.
- [`audio\dsp\liquid_logger_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17579) — Удалить журнал и освободить всю внутреннюю память.
- [`audio\dsp\liquid_logger_get_config`](../../docs/core_catalog/bindings/audio.lm2#L19990)
- [`audio\dsp\liquid_logger_get_level`](../../docs/core_catalog/bindings/audio.lm2#L19995) — Получить уровень сообщений основного вывода журнала.
- [`audio\dsp\liquid_logger_get_num_callbacks`](../../docs/core_catalog/bindings/audio.lm2#L20000) — Получить текущее число callback.
- [`audio\dsp\liquid_logger_get_num_debug`](../../docs/core_catalog/bindings/audio.lm2#L20005) — Получить число сообщений журнала уровня `debug`.
- [`audio\dsp\liquid_logger_get_num_error`](../../docs/core_catalog/bindings/audio.lm2#L20010) — Получить число сообщений журнала уровня `error`.
- [`audio\dsp\liquid_logger_get_num_events`](../../docs/core_catalog/bindings/audio.lm2#L20015) — Получить общее число событий журнала.
- [`audio\dsp\liquid_logger_get_num_fatal`](../../docs/core_catalog/bindings/audio.lm2#L20020) — Получить число сообщений журнала уровня `fatal`.
- [`audio\dsp\liquid_logger_get_num_info`](../../docs/core_catalog/bindings/audio.lm2#L20025) — Получить число сообщений журнала уровня `info`.
- [`audio\dsp\liquid_logger_get_num_trace`](../../docs/core_catalog/bindings/audio.lm2#L20030) — Получить число сообщений журнала уровня `trace`.
- [`audio\dsp\liquid_logger_get_num_warn`](../../docs/core_catalog/bindings/audio.lm2#L20035) — Получить число сообщений журнала уровня `warning`.
- [`audio\dsp\liquid_logger_print`](../../docs/core_catalog/bindings/audio.lm2#L17584) — Вывести сведения о журнале в `stdout`.
- [`audio\dsp\liquid_logger_reset`](../../docs/core_catalog/bindings/audio.lm2#L17589) — Сбросить счётчики и уровень журнала, удалить callback.
- [`audio\dsp\liquid_logger_set_config`](../../docs/core_catalog/bindings/audio.lm2#L7108) — Задать конфигурацию отображения выходных данных.
- [`audio\dsp\liquid_logger_set_config_str`](../../docs/core_catalog/bindings/audio.lm2#L8214) — Настроить объект журналирования по строке.
- [`audio\dsp\liquid_logger_set_level`](../../docs/core_catalog/bindings/audio.lm2#L7119)
- [`audio\dsp\liquid_logger_set_lock`](../../docs/core_catalog/bindings/audio.lm2#L7266) — Задать функцию блокировки с контекстом.
- [`audio\dsp\liquid_lowergammaf`](../../docs/core_catalog/bindings/audio.lm2#L5049)
- [`audio\dsp\liquid_triangular`](../../docs/core_catalog/bindings/audio.lm2#L20498)
- [`audio\dsp\liquid_uppergammaf`](../../docs/core_catalog/bindings/audio.lm2#L5054)
- [`audio\dsp\sincf`](../../docs/core_catalog/bindings/audio.lm2#L4863) — Вычислить `sin(πx)/(πx)`.
- [`audio\dsp\triangular`](../../docs/core_catalog/bindings/audio.lm2#L20503)


<a id="family-dsp-phase"></a>
### Фаза, масштаб и единицы

| Аргументы | Назначение и использование |
| --- | --- |
| `_theta`, `_n` | Массив из `_n` фаз в радианах; `unwrap` изменяет его на месте, устраняя скачки на 2π. |
| `_v`, `_val`, `_unit`, `_scale` | Число для представления с масштабным множителем; `_unit`/`_scale` получают выбранную единицу и масштаб. |

- [`audio\dsp\liquid_convert_units`](../../docs/core_catalog/bindings/audio.lm2#L20209) — Преобразовать значение к метрическому масштабу и вернуть приставку единицы: `0.01397` становится `13.97 m`.
- [`audio\dsp\liquid_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L5124) — Получить масштаб константы, в том числе для графиков.
- [`audio\dsp\liquid_unwrap_phase`](../../docs/core_catalog/bindings/audio.lm2#L11322) — Развернуть фазу массива базовым методом.
- [`audio\dsp\liquid_unwrap_phase2`](../../docs/core_catalog/bindings/audio.lm2#L11327) — Развернуть фазу массива расширенным методом.


<a id="family-dsp-integer"></a>
### Целочисленные вспомогательные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `_n`, `_p`, `_q`, `_base`, `_exp`, `_k`, `_x` | Целые аргументы факторизации, модульной степени, проверки простоты или битовой операции. |
| `_factors`, `_num_factors` | Массив найденных множителей и место для их количества. |

- [`audio\dsp\liquid_factor`](../../docs/core_catalog/bindings/audio.lm2#L13988) — Разложить число на простые множители.
- [`audio\dsp\liquid_factorialf`](../../docs/core_catalog/bindings/audio.lm2#L20716)
- [`audio\dsp\liquid_gcd`](../../docs/core_catalog/bindings/audio.lm2#L20878) — Вычислить наибольший общий делитель целых `p` и `q`.
- [`audio\dsp\liquid_is_prime`](../../docs/core_catalog/bindings/audio.lm2#L20721) — Проверить, является ли число простым.
- [`audio\dsp\liquid_modpow`](../../docs/core_catalog/bindings/audio.lm2#L20379) — Вычислить `c = base^exp mod n`.
- [`audio\dsp\liquid_nchoosek`](../../docs/core_catalog/bindings/audio.lm2#L20757)
- [`audio\dsp\liquid_nextpow2`](../../docs/core_catalog/bindings/audio.lm2#L20972) — Получить показатель ближайшей сверху степени двойки: `ceil(log2(_x))`.
- [`audio\dsp\liquid_primitive_root`](../../docs/core_catalog/bindings/audio.lm2#L20726) — Найти наименьший первообразный корень по модулю `_n`.
- [`audio\dsp\liquid_primitive_root_prime`](../../docs/core_catalog/bindings/audio.lm2#L20731) — Найти наименьший первообразный корень по модулю простого `_n`.
- [`audio\dsp\liquid_totient`](../../docs/core_catalog/bindings/audio.lm2#L20736) — Вычислить функцию Эйлера.
- [`audio\dsp\liquid_unique_factor`](../../docs/core_catalog/bindings/audio.lm2#L13993) — Получить различные простые множители числа.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
