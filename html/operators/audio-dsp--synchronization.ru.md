# Синхронизация и оценка канала

Синхронизация и оценка канала — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Синхронизация восстанавливает время символов, частоту и фазу по принятому потоку. Детекторы ищут известную последовательность, эквалайзеры компенсируют канал, а отслеживающие объекты обновляют оценки по мере поступления отсчётов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-synchronization"></a>
## Синхронизация и оценка канала

Восстановление временных и фазовых параметров сигнала, оценка и компенсация канала.


<a id="family-dsp-detector"></a>
### Обнаружение и синхронизация последовательности

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_v`, `_s`, `_s_len` | Эталонная последовательность для поиска и её длина. |
| `_x`, `_n`, `_buf_len` | Входной сигнал и число входных отсчётов. |
| `_threshold`, `_dphi_max` | Порог обнаружения и предел поиска частотного рассогласования в радианах на отсчёт. |
| `_dphi_hat`, `_tau_hat`, `_rxy`, `_g` | Оценки частотного/временного рассогласования, корреляции и амплитуды. |
| `_ftype`, `_k`, `_m`, `_beta` | Тип прототипа; в импульсных фильтрах `_k` — отсчётов на символ, `_m` — задержка в символах, `_beta` — roll-off, `_dt`/`_mu` — дробное смещение отсчёта. |
| `_callback`, `_context` | Callback обнаружения и пользовательские данные. |

- [`audio\dsp\bpresync_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23190) — Создать синхронизатор перед демодуляцией по внешней последовательности.
- [`audio\dsp\bpresync_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23205) — Удалить синхронизатор перед демодуляцией и освободить всю внутреннюю память.
- [`audio\dsp\bpresync_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23217) — Вычислить корреляцию исходной последовательности с внутренним входным буфером.
- [`audio\dsp\bpresync_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23231) — Вывести внутреннее состояние синхронизатора перед демодуляцией.
- [`audio\dsp\bpresync_cccf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23243) — Добавить отсчёт в синхронизатор перед демодуляцией.
- [`audio\dsp\bpresync_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23256) — Сбросить внутреннее состояние синхронизатора перед демодуляцией.
- [`audio\dsp\bsync_cccf_correlate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23458) — Вычислить корреляцию входного сигнала с внутренней последовательностью.
- [`audio\dsp\bsync_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23472) — Создать `bsync` по заданной корреляционной последовательности.
- [`audio\dsp\bsync_cccf_create_msequence`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23485) — Создать двоичный синхронизатор по m-последовательности.
- [`audio\dsp\bsync_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23498) — Удалить двоичный синхронизатор и освободить всю внутреннюю память.
- [`audio\dsp\bsync_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23510) — Вывести внутренние данные объекта в `stdout`.
- [`audio\dsp\bsync_crcf_correlate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23522) — Вычислить корреляцию входного сигнала с внутренней последовательностью.
- [`audio\dsp\bsync_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23536) — Создать `bsync` по заданной корреляционной последовательности.
- [`audio\dsp\bsync_crcf_create_msequence`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23549) — Создать двоичный синхронизатор по m-последовательности.
- [`audio\dsp\bsync_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23562) — Удалить двоичный синхронизатор и освободить всю внутреннюю память.
- [`audio\dsp\bsync_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23574) — Вывести внутренние данные объекта в `stdout`.
- [`audio\dsp\bsync_rrrf_correlate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23586) — Вычислить корреляцию входного сигнала с внутренней последовательностью.
- [`audio\dsp\bsync_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23600) — Создать `bsync` по заданной корреляционной последовательности.
- [`audio\dsp\bsync_rrrf_create_msequence`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23613) — Создать двоичный синхронизатор по m-последовательности.
- [`audio\dsp\bsync_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23626) — Удалить двоичный синхронизатор и освободить всю внутреннюю память.
- [`audio\dsp\bsync_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23638) — Вывести внутренние данные объекта в `stdout`.
- [`audio\dsp\detector_cccf_correlate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25216) — Пропустить отсчёт через коррелятор детектора перед демодуляцией.
- [`audio\dsp\detector_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25232)
- [`audio\dsp\detector_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25247) — Удалить детектор перед демодуляцией.
- [`audio\dsp\detector_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25259) — Вывести внутреннее состояние детектора перед демодуляцией.
- [`audio\dsp\detector_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25271) — Сбросить внутреннее состояние детектора перед демодуляцией.
- [`audio\dsp\presync_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44972) — Создать синхронизатор перед демодуляцией по внешней последовательности.
- [`audio\dsp\presync_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44987) — Удалить синхронизатор перед демодуляцией и освободить всю внутреннюю память.
- [`audio\dsp\presync_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44999) — Вычислить корреляцию исходной последовательности с внутренним входным буфером.
- [`audio\dsp\presync_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45013) — Вывести внутреннее состояние синхронизатора перед демодуляцией.
- [`audio\dsp\presync_cccf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45025) — Добавить отсчёт в синхронизатор перед демодуляцией.
- [`audio\dsp\presync_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45038) — Сбросить внутреннее состояние синхронизатора перед демодуляцией.
- [`audio\dsp\qdetector_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45050) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\qdetector_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45062) — Создать детектор с произвольной последовательностью.
- [`audio\dsp\qdetector_cccf_create_linear`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45110) — Создать детектор по последовательности символов с внутренним линейным интерполятором.
- [`audio\dsp\qdetector_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45127) — Удалить синхронизатор и освободить всю внутреннюю память.
- [`audio\dsp\qdetector_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45139) — Найти последовательность детектором и вернуть указатель на выровненные буферизованные отсчёты.
- [`audio\dsp\qdetector_cccf_get_buf_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45152) — Получить длину выходного буфера после обнаружения.
- [`audio\dsp\qdetector_cccf_get_dphi`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45164) — Получить оценку смещения частоты несущей обнаруженного кадра.
- [`audio\dsp\qdetector_cccf_get_gamma`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45176) — Получить усиление канала обнаруженного кадра.
- [`audio\dsp\qdetector_cccf_get_phi`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45188) — Получить оценку смещения фазы несущей обнаруженного кадра.
- [`audio\dsp\qdetector_cccf_get_range`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45200) — Получить диапазон поиска смещения несущей.
- [`audio\dsp\qdetector_cccf_get_rxy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45212) — Получить выход коррелятора обнаруженного кадра.
- [`audio\dsp\qdetector_cccf_get_seq_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45224) — Получить длину исходной последовательности.
- [`audio\dsp\qdetector_cccf_get_sequence`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45236) — Получить указатель на исходную последовательность.
- [`audio\dsp\qdetector_cccf_get_tau`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45248) — Получить оценку дробного временного смещения обнаруженного кадра.
- [`audio\dsp\qdetector_cccf_get_threshold`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45260)
- [`audio\dsp\qdetector_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45272) — Вывести сведения о синхронизаторе в `stdout`.
- [`audio\dsp\qdetector_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45284) — Сбросить внутренний буфер синхронизатора.
- [`audio\dsp\qdetector_cccf_set_range`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45296) — Задать диапазон поиска смещения несущей; его увеличение требует больше вычислений в `execute()`.
- [`audio\dsp\qdetector_cccf_set_range_index`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45309) — Задать диапазон поиска смещения несущей по индексу смещения FFT.
- [`audio\dsp\qdetector_cccf_set_threshold`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45322) — Задать порог обнаружения от `0` до `1`; подходящее начальное значение — `0.5`.
- [`audio\dsp\qdsync_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45335) — Рекурсивно скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\qdsync_cccf_create_linear`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45369) — Создать детектор с произвольной последовательностью.
- [`audio\dsp\qdsync_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45388) — Удалить синхронизатор и освободить всю внутреннюю память.
- [`audio\dsp\qdsync_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45400) — Обработать блок отсчётов.
- [`audio\dsp\qdsync_cccf_get_dphi`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45414) — Получить оценку смещения частоты синхронизатора после обнаружения кадра.
- [`audio\dsp\qdsync_cccf_get_gamma`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45426) — Получить усиление канала синхронизатора после обнаружения кадра.
- [`audio\dsp\qdsync_cccf_get_phi`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45438) — Получить оценку фазового смещения синхронизатора после обнаружения кадра.
- [`audio\dsp\qdsync_cccf_get_range`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45450) — Получить диапазон поиска смещения несущей.
- [`audio\dsp\qdsync_cccf_get_rxy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45462) — Получить выход коррелятора синхронизатора после обнаружения кадра.
- [`audio\dsp\qdsync_cccf_get_seq_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45474) — Получить длину исходной последовательности.
- [`audio\dsp\qdsync_cccf_get_sequence`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45486) — Получить указатель на исходную последовательность.
- [`audio\dsp\qdsync_cccf_get_tau`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45498) — Получить дробное временное смещение синхронизатора после обнаружения кадра.
- [`audio\dsp\qdsync_cccf_get_threshold`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45510)
- [`audio\dsp\qdsync_cccf_is_detected`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45522)
- [`audio\dsp\qdsync_cccf_is_open`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45534)
- [`audio\dsp\qdsync_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45546) — Вывести сведения о синхронизаторе в `stdout`.
- [`audio\dsp\qdsync_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45558) — Сбросить внутренний буфер синхронизатора.
- [`audio\dsp\qdsync_cccf_set_buf_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45570) — Задать размер буфера callback — число символов, передаваемых при каждом вызове.
- [`audio\dsp\qdsync_cccf_set_callback`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45583) — Задать пользовательский callback.
- [`audio\dsp\qdsync_cccf_set_context`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45596) — Задать пользовательское значение контекста.
- [`audio\dsp\qdsync_cccf_set_range`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45609) — Задать диапазон поиска смещения несущей.
- [`audio\dsp\qdsync_cccf_set_threshold`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45622)


<a id="family-dsp-channel"></a>
### Модель канала

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Входные `_x` и выходные `_y` отсчёты; блочные формы обрабатывают `_n` элементов. |
| `_frequency`, `_phase` | Сдвиг несущей в радианах на отсчёт и начальная фаза в радианах. |
| `_h`, `_h_len` | Коэффициенты фильтра и число коэффициентов. |
| `_sigma`, `_fd` | Параметры изменения затухания канала: стандартное отклонение и нормированная частота Doppler. |
| `_std`, `_tau` | Для изменяющегося multipath-канала: стандартное отклонение коэффициентов и нормированное время когерентности (0 < `_tau` < 1). |

- [`audio\dsp\channel_cccf_add_carrier_offset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24118) — Добавить смещение несущей канала.
- [`audio\dsp\channel_cccf_add_multipath`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24132) — Добавить многолучевые искажения канала.
- [`audio\dsp\channel_cccf_add_shadowing`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24146) — Добавить медленно меняющееся затенение канала.
- [`audio\dsp\channel_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24160) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\channel_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24172) — Создать модель канала с параметрами по умолчанию.
- [`audio\dsp\channel_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24183) — Удалить модель канала и освободить всю внутреннюю память.
- [`audio\dsp\channel_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24195) — Применить искажения канала к одному входному отсчёту.
- [`audio\dsp\channel_cccf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24209) — Применить искажения канала к блоку отсчётов.
- [`audio\dsp\channel_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24224) — Вывести внутренние данные модели канала в стандартный вывод.
- [`audio\dsp\tvmpch_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52475) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\tvmpch_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52487) — Создать изменяющуюся во времени модель многолучевого канала с заданными числом коэффициентов, их стандартным отклонением и временем когерентности.
- [`audio\dsp\tvmpch_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52501) — Удалить модель канала и освободить всю внутреннюю память.
- [`audio\dsp\tvmpch_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52513)
- [`audio\dsp\tvmpch_cccf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52526) — Применить искажения канала к блоку отсчётов.
- [`audio\dsp\tvmpch_cccf_execute_one`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52541) — Обработать один отсчёт фильтром; эквивалентно `push()` и `execute()`.
- [`audio\dsp\tvmpch_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52555) — Вывести внутренние данные модели канала в стандартный вывод.
- [`audio\dsp\tvmpch_cccf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52567) — Добавить отсчёт в эмулятор.
- [`audio\dsp\tvmpch_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52580) — Сбросить состояние канала и очистить внутренние буферы.


<a id="family-dsp-equalizer"></a>
### Адаптивные эквалайзеры

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_h`, `_w`, `_n` | Коэффициенты эквалайзера и их число; обучение обновляет коэффициенты состояния. |
| `_x`, `_y`, `_d`, `_d_hat` | Вход, результат фильтрации, желаемый учебный символ и оценённый символ. |
| `_k` | Отсчётов на символ при обработке обучающей последовательности. |
| `_mu`, `_lambda` | Шаг обучения LMS и коэффициент забывания RLS. |
| `_type`, `_k`, `_m`, `_beta`, `_dt`, `_mu` | Тип прототипа; в импульсных фильтрах `_k` — отсчётов на символ, `_m` — задержка в символах, `_beta` — roll-off, `_dt`/`_mu` — дробное смещение отсчёта. |

- [`audio\dsp\eqlms_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26331) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\eqlms_cccf_copy_coefficients`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26343) — Скопировать внутренние коэффициенты во внешний буфер.
- [`audio\dsp\eqlms_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26356) — Создать LMS-эквалайзер с внешними начальными коэффициентами.
- [`audio\dsp\eqlms_cccf_create_lowpass`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26369) — Создать LMS-эквалайзер, инициализированный фильтром нижних частот.
- [`audio\dsp\eqlms_cccf_create_rnyquist`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26382) — Создать LMS-эквалайзер с начальными коэффициентами корневого фильтра Nyquist.
- [`audio\dsp\eqlms_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26413) — Удалить эквалайзер и освободить всю внутреннюю память.
- [`audio\dsp\eqlms_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26425) — Вычислить и вернуть внутреннее скалярное произведение.
- [`audio\dsp\eqlms_cccf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26438) — Обработать блок алгоритмом постоянного модуля с децимацией по `_k` отсчётов.
- [`audio\dsp\eqlms_cccf_get_bw`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26454) — Получить скорость обучения эквалайзера.
- [`audio\dsp\eqlms_cccf_get_coefficients`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26466) — Получить указатель на массив коэффициентов.
- [`audio\dsp\eqlms_cccf_get_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26478) — Получить длину эквалайзера — число внутренних коэффициентов.
- [`audio\dsp\eqlms_cccf_get_weights`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26490) — Получить внутренние коэффициенты эквалайзера.
- [`audio\dsp\eqlms_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26503) — Вывести внутреннее состояние эквалайзера.
- [`audio\dsp\eqlms_cccf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26515) — Добавить отсчёт во внутренний буфер эквалайзера.
- [`audio\dsp\eqlms_cccf_push_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26528) — Добавить блок отсчётов во внутренний буфер эквалайзера.
- [`audio\dsp\eqlms_cccf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26542) — Пересоздать LMS-эквалайзер с внешними начальными коэффициентами.
- [`audio\dsp\eqlms_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26556) — Сбросить эквалайзер и очистить внутреннее состояние.
- [`audio\dsp\eqlms_cccf_set_bw`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26568) — Задать скорость обучения эквалайзера.
- [`audio\dsp\eqlms_cccf_step`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26581) — Выполнить один цикл обучения эквалайзера.
- [`audio\dsp\eqlms_cccf_step_blind`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26595) — Выполнить один цикл слепого обучения эквалайзера.
- [`audio\dsp\eqlms_cccf_train`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26608) — Обучить эквалайзер на группе отсчётов.
- [`audio\dsp\eqlms_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26624) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\eqlms_rrrf_copy_coefficients`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26636) — Скопировать внутренние коэффициенты во внешний буфер.
- [`audio\dsp\eqlms_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26649) — Создать LMS-эквалайзер с внешними начальными коэффициентами.
- [`audio\dsp\eqlms_rrrf_create_lowpass`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26662) — Создать LMS-эквалайзер, инициализированный фильтром нижних частот.
- [`audio\dsp\eqlms_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26675) — Создать LMS-эквалайзер с начальными коэффициентами корневого фильтра Nyquist.
- [`audio\dsp\eqlms_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26706) — Удалить эквалайзер и освободить всю внутреннюю память.
- [`audio\dsp\eqlms_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26718) — Вычислить и вернуть внутреннее скалярное произведение.
- [`audio\dsp\eqlms_rrrf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26731) — Обработать блок алгоритмом постоянного модуля с децимацией по `_k` отсчётов.
- [`audio\dsp\eqlms_rrrf_get_bw`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26747) — Получить скорость обучения эквалайзера.
- [`audio\dsp\eqlms_rrrf_get_coefficients`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26759) — Получить указатель на массив коэффициентов.
- [`audio\dsp\eqlms_rrrf_get_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26771) — Получить длину эквалайзера — число внутренних коэффициентов.
- [`audio\dsp\eqlms_rrrf_get_weights`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26783) — Получить внутренние коэффициенты эквалайзера.
- [`audio\dsp\eqlms_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26796) — Вывести внутреннее состояние эквалайзера.
- [`audio\dsp\eqlms_rrrf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26808) — Добавить отсчёт во внутренний буфер эквалайзера.
- [`audio\dsp\eqlms_rrrf_push_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26821) — Добавить блок отсчётов во внутренний буфер эквалайзера.
- [`audio\dsp\eqlms_rrrf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26835) — Пересоздать LMS-эквалайзер с внешними начальными коэффициентами.
- [`audio\dsp\eqlms_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26849) — Сбросить эквалайзер и очистить внутреннее состояние.
- [`audio\dsp\eqlms_rrrf_set_bw`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26861) — Задать скорость обучения эквалайзера.
- [`audio\dsp\eqlms_rrrf_step`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26874) — Выполнить один цикл обучения эквалайзера.
- [`audio\dsp\eqlms_rrrf_step_blind`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26888) — Выполнить один цикл слепого обучения эквалайзера.
- [`audio\dsp\eqlms_rrrf_train`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26901) — Обучить эквалайзер на группе отсчётов.
- [`audio\dsp\eqrls_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26917) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\eqrls_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26929) — Создать RLS-эквалайзер с внешними начальными коэффициентами.
- [`audio\dsp\eqrls_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26942) — Удалить эквалайзер и освободить всю внутреннюю память.
- [`audio\dsp\eqrls_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26954) — Вычислить и вернуть внутреннее скалярное произведение.
- [`audio\dsp\eqrls_cccf_get_bw`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26967) — Получить скорость обучения эквалайзера.
- [`audio\dsp\eqrls_cccf_get_weights`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26979) — Получить внутренние коэффициенты эквалайзера.
- [`audio\dsp\eqrls_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26992) — Вывести внутреннее состояние эквалайзера.
- [`audio\dsp\eqrls_cccf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27004) — Добавить отсчёт во внутренний буфер эквалайзера.
- [`audio\dsp\eqrls_cccf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27017) — Пересоздать эквалайзер с внешними начальными коэффициентами.
- [`audio\dsp\eqrls_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27031) — Сбросить эквалайзер и очистить внутреннее состояние.
- [`audio\dsp\eqrls_cccf_set_bw`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27043) — Задать скорость обучения эквалайзера.
- [`audio\dsp\eqrls_cccf_step`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27056) — Выполнить один цикл обучения эквалайзера.
- [`audio\dsp\eqrls_cccf_train`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27070) — Обучить эквалайзер на группе отсчётов.
- [`audio\dsp\eqrls_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27086) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\eqrls_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27098) — Создать RLS-эквалайзер с внешними начальными коэффициентами.
- [`audio\dsp\eqrls_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27111) — Удалить эквалайзер и освободить всю внутреннюю память.
- [`audio\dsp\eqrls_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27123) — Вычислить и вернуть внутреннее скалярное произведение.
- [`audio\dsp\eqrls_rrrf_get_bw`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27136) — Получить скорость обучения эквалайзера.
- [`audio\dsp\eqrls_rrrf_get_weights`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27148) — Получить внутренние коэффициенты эквалайзера.
- [`audio\dsp\eqrls_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27161) — Вывести внутреннее состояние эквалайзера.
- [`audio\dsp\eqrls_rrrf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27173) — Добавить отсчёт во внутренний буфер эквалайзера.
- [`audio\dsp\eqrls_rrrf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27186) — Пересоздать эквалайзер с внешними начальными коэффициентами.
- [`audio\dsp\eqrls_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27200) — Сбросить эквалайзер и очистить внутреннее состояние.
- [`audio\dsp\eqrls_rrrf_set_bw`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27212) — Задать скорость обучения эквалайзера.
- [`audio\dsp\eqrls_rrrf_step`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27225) — Выполнить один цикл обучения эквалайзера.
- [`audio\dsp\eqrls_rrrf_train`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27239) — Обучить эквалайзер на группе отсчётов.


<a id="family-dsp-pilot"></a>
### Пилотные символы

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_payload_len`, `_pilot_spacing` | Число полезных символов и шаг pilot-символов. |
| `_payload`, `_frame` | Полезные символы и кадр с pilot; генератор вставляет pilot, синхронизатор восстанавливает полезные символы. |

- [`audio\dsp\qpilot_num_pilots`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46008) — Получить число пилотных символов кадра.
- [`audio\dsp\qpilotgen_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46021) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\qpilotgen_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46033) — Создать кодировщик пакетов.
- [`audio\dsp\qpilotgen_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46046) — Удалить объект и освободить всю внутреннюю память.
- [`audio\dsp\qpilotgen_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46058) — Вставить пилотные символы во входную последовательность.
- [`audio\dsp\qpilotgen_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46084) — Вывести сведения о генераторе пакетов в `stdout`.
- [`audio\dsp\qpilotgen_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46096) — Пересоздать кодировщик пакетов.
- [`audio\dsp\qpilotgen_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46110) — Вернуть генератор пакетов в исходное состояние.
- [`audio\dsp\qpilotsync_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46122) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\qpilotsync_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46134)
- [`audio\dsp\qpilotsync_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46147) — Удалить объект и освободить всю внутреннюю память.
- [`audio\dsp\qpilotsync_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46159) — Восстановить символы принятого кадра.
- [`audio\dsp\qpilotsync_get_dphi`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46173) — Получить оценку смещения частоты несущей в радианах на отсчёт.
- [`audio\dsp\qpilotsync_get_evm`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46185) — Получить оценку модуля вектора ошибки в децибелах.
- [`audio\dsp\qpilotsync_get_gain`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46209) — Получить линейную оценку усиления сигнала.
- [`audio\dsp\qpilotsync_get_phi`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46221) — Получить оценку смещения фазы несущей в радианах.
- [`audio\dsp\qpilotsync_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46233) — Вывести сведения о генераторе пакетов в `stdout`.
- [`audio\dsp\qpilotsync_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46245)
- [`audio\dsp\qpilotsync_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46259) — Вернуть синхронизатор пакетов в исходное состояние.


<a id="family-dsp-symsync"></a>
### Время символов

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_k`, `_k_out`, `_M` | Входных/выходных отсчётов на символ и число фаз банка синхронизации. |
| `_h`, `_h_len` | Коэффициенты фильтра и число коэффициентов. |
| `_x`, `_nx`, `_y`, `_ny` | Входной блок из `_nx` отсчётов, выходной буфер и место для фактического числа выходных отсчётов. |
| `_bt`, `_rate`, `_del` | Полоса контура, отношение частот и поправка временного положения символа. |
| `_type`, `_k`, `_m`, `_beta` | Тип прототипа; в импульсных фильтрах `_k` — отсчётов на символ, `_m` — задержка в символах, `_beta` — roll-off, `_dt`/`_mu` — дробное смещение отсчёта. |

- [`audio\dsp\symsync_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51184) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\symsync_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51196) — Создать синхронизатор с внешними коэффициентами.
- [`audio\dsp\symsync_crcf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51211) — Создать символьный синхронизатор на интерполирующем фильтре Kaiser.
- [`audio\dsp\symsync_crcf_create_rnyquist`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51226) — Создать символьный синхронизатор по корневому прототипу Nyquist.
- [`audio\dsp\symsync_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51242) — Удалить символьный синхронизатор и освободить всю внутреннюю память.
- [`audio\dsp\symsync_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51254) — Синхронизировать входной массив данных.
- [`audio\dsp\symsync_crcf_get_del`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51270) — Получить внутренний размер шага синхронизатора.
- [`audio\dsp\symsync_crcf_get_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51282) — Получить внутреннее отношение частот ресемплинга синхронизатора.
- [`audio\dsp\symsync_crcf_get_tau`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51294)
- [`audio\dsp\symsync_crcf_is_locked`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51306) — Получить состояние фиксации петли символьной синхронизации: `1` — зафиксирована, `0` — свободна.
- [`audio\dsp\symsync_crcf_lock`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51318) — Зафиксировать петлю управления символьного синхронизатора.
- [`audio\dsp\symsync_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51330) — Вывести параметры символьного синхронизатора в `stdout`.
- [`audio\dsp\symsync_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51342) — Сбросить внутреннее состояние символьного синхронизатора.
- [`audio\dsp\symsync_crcf_set_del`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51354) — Задать внутренний размер шага синхронизатора.
- [`audio\dsp\symsync_crcf_set_lf_bw`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51367)
- [`audio\dsp\symsync_crcf_set_output_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51380) — Задать число выходных отсчётов синхронизатора на символ.
- [`audio\dsp\symsync_crcf_set_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51393) — Задать внутреннее отношение частот ресемплинга синхронизатора.
- [`audio\dsp\symsync_crcf_unlock`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51406) — Снять фиксацию петли управления символьного синхронизатора.
- [`audio\dsp\symsync_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51418) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\symsync_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51430) — Создать синхронизатор с внешними коэффициентами.
- [`audio\dsp\symsync_rrrf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51445) — Создать символьный синхронизатор на интерполирующем фильтре Kaiser.
- [`audio\dsp\symsync_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51460) — Создать символьный синхронизатор по корневому прототипу Nyquist.
- [`audio\dsp\symsync_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51476) — Удалить символьный синхронизатор и освободить всю внутреннюю память.
- [`audio\dsp\symsync_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51488) — Синхронизировать входной массив данных.
- [`audio\dsp\symsync_rrrf_get_del`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51504) — Получить внутренний размер шага синхронизатора.
- [`audio\dsp\symsync_rrrf_get_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51516) — Получить внутреннее отношение частот ресемплинга синхронизатора.
- [`audio\dsp\symsync_rrrf_get_tau`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51528)
- [`audio\dsp\symsync_rrrf_is_locked`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51540) — Получить состояние фиксации петли символьной синхронизации: `1` — зафиксирована, `0` — свободна.
- [`audio\dsp\symsync_rrrf_lock`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51552) — Зафиксировать петлю управления символьного синхронизатора.
- [`audio\dsp\symsync_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51564) — Вывести параметры символьного синхронизатора в `stdout`.
- [`audio\dsp\symsync_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51576) — Сбросить внутреннее состояние символьного синхронизатора.
- [`audio\dsp\symsync_rrrf_set_del`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51588) — Задать внутренний размер шага синхронизатора.
- [`audio\dsp\symsync_rrrf_set_lf_bw`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51601)
- [`audio\dsp\symsync_rrrf_set_output_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51614) — Задать число выходных отсчётов синхронизатора на символ.
- [`audio\dsp\symsync_rrrf_set_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51627) — Задать внутреннее отношение частот ресемплинга синхронизатора.
- [`audio\dsp\symsync_rrrf_unlock`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51640) — Снять фиксацию петли управления символьного синхронизатора.


<a id="family-dsp-symtrack"></a>
### Отслеживание символов

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_ftype`, `_k`, `_m`, `_beta` | Тип прототипа; в импульсных фильтрах `_k` — отсчётов на символ, `_m` — задержка в символах, `_beta` — roll-off, `_dt`/`_mu` — дробное смещение отсчёта. |
| `_ms` | Схема модуляции для слежения за символами. |
| `_x`, `_nx`, `_y`, `_ny` | Входной сигнал, его длина, выходные символы и фактическое число выходов. |
| `_dphi`, `_phi`, `_bw` | Оценки частотной/фазовой ошибки и полоса контура слежения. |

- [`audio\dsp\symtrack_cccf_adjust_frequency`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51652) — Скорректировать частоту внутреннего NCO.
- [`audio\dsp\symtrack_cccf_adjust_phase`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51665) — Скорректировать фазу внутреннего NCO.
- [`audio\dsp\symtrack_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51678) — Создать устройство слежения за символами с заданными параметрами.
- [`audio\dsp\symtrack_cccf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51694) — Создать устройство слежения за символами с параметрами по умолчанию.
- [`audio\dsp\symtrack_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51705) — Удалить устройство слежения за символами и освободить всю внутреннюю память.
- [`audio\dsp\symtrack_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51717) — Синхронизировать один входной отсчёт.
- [`audio\dsp\symtrack_cccf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51732) — Синхронизировать входной массив данных.
- [`audio\dsp\symtrack_cccf_get_bandwidth`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51748) — Получить внутреннюю ширину полосы `symtrack`.
- [`audio\dsp\symtrack_cccf_get_beta`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51760) — Получить коэффициент избыточной полосы фильтра `symtrack`.
- [`audio\dsp\symtrack_cccf_get_ftype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51772) — Получить тип фильтра `symtrack`.
- [`audio\dsp\symtrack_cccf_get_k`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51784) — Получить число отсчётов на символ `symtrack`.
- [`audio\dsp\symtrack_cccf_get_m`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51796) — Получить полудлину фильтра `symtrack` в символах.
- [`audio\dsp\symtrack_cccf_get_modscheme`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51808) — Получить схему модуляции `symtrack`.
- [`audio\dsp\symtrack_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51820) — Вывести параметры устройства слежения за символами.
- [`audio\dsp\symtrack_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51832) — Сбросить внутреннее состояние устройства слежения за символами.
- [`audio\dsp\symtrack_cccf_set_bandwidth`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51844) — Задать внутреннюю ширину полосы `symtrack`.
- [`audio\dsp\symtrack_cccf_set_eq_cm`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51857) — Выбрать эквализацию `symtrack` по постоянному модулю, используемую по умолчанию.
- [`audio\dsp\symtrack_cccf_set_eq_dd`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51869) — Выбрать эквализацию `symtrack` по принятым решениям.
- [`audio\dsp\symtrack_cccf_set_eq_off`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51881)
- [`audio\dsp\symtrack_cccf_set_modscheme`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51893) — Задать схему модуляции `symtrack`.
- [`audio\dsp\symtrack_rrrf_adjust_frequency`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51906) — Скорректировать частоту внутреннего NCO.
- [`audio\dsp\symtrack_rrrf_adjust_phase`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51919) — Скорректировать фазу внутреннего NCO.
- [`audio\dsp\symtrack_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51932) — Создать устройство слежения за символами с заданными параметрами.
- [`audio\dsp\symtrack_rrrf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51948) — Создать устройство слежения за символами с параметрами по умолчанию.
- [`audio\dsp\symtrack_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51959) — Удалить устройство слежения за символами и освободить всю внутреннюю память.
- [`audio\dsp\symtrack_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51971) — Синхронизировать один входной отсчёт.
- [`audio\dsp\symtrack_rrrf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51986) — Синхронизировать входной массив данных.
- [`audio\dsp\symtrack_rrrf_get_bandwidth`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52002) — Получить внутреннюю ширину полосы `symtrack`.
- [`audio\dsp\symtrack_rrrf_get_beta`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52014) — Получить коэффициент избыточной полосы фильтра `symtrack`.
- [`audio\dsp\symtrack_rrrf_get_ftype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52026) — Получить тип фильтра `symtrack`.
- [`audio\dsp\symtrack_rrrf_get_k`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52038) — Получить число отсчётов на символ `symtrack`.
- [`audio\dsp\symtrack_rrrf_get_m`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52050) — Получить полудлину фильтра `symtrack` в символах.
- [`audio\dsp\symtrack_rrrf_get_modscheme`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52062) — Получить схему модуляции `symtrack`.
- [`audio\dsp\symtrack_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52074) — Вывести параметры устройства слежения за символами.
- [`audio\dsp\symtrack_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52086) — Сбросить внутреннее состояние устройства слежения за символами.
- [`audio\dsp\symtrack_rrrf_set_bandwidth`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52098) — Задать внутреннюю ширину полосы `symtrack`.
- [`audio\dsp\symtrack_rrrf_set_eq_cm`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52111) — Выбрать эквализацию `symtrack` по постоянному модулю, используемую по умолчанию.
- [`audio\dsp\symtrack_rrrf_set_eq_dd`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52123) — Выбрать эквализацию `symtrack` по принятым решениям.
- [`audio\dsp\symtrack_rrrf_set_eq_off`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52135)
- [`audio\dsp\symtrack_rrrf_set_modscheme`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52147) — Задать схему модуляции `symtrack`.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
