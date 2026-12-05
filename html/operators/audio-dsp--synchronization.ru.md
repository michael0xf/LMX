# Синхронизация и оценка канала

Синхронизация и оценка канала — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Синхронизация восстанавливает время символов, частоту и фазу по принятому потоку. Детекторы ищут известную последовательность, эквалайзеры компенсируют канал, а отслеживающие объекты обновляют оценки по мере поступления отсчётов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L4636) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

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

- [`audio\dsp\bpresync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L12810) — Создать синхронизатор перед демодуляцией по внешней последовательности.
- [`audio\dsp\bpresync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15639) — Удалить синхронизатор перед демодуляцией и освободить всю внутреннюю память.
- [`audio\dsp\bpresync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9540) — Вычислить корреляцию исходной последовательности с внутренним входным буфером.
- [`audio\dsp\bpresync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L15644) — Вывести внутреннее состояние синхронизатора перед демодуляцией.
- [`audio\dsp\bpresync_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L19833) — Добавить отсчёт в синхронизатор перед демодуляцией.
- [`audio\dsp\bpresync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L15649) — Сбросить внутреннее состояние синхронизатора перед демодуляцией.
- [`audio\dsp\bsync_cccf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L7330) — Вычислить корреляцию входного сигнала с внутренней последовательностью.
- [`audio\dsp\bsync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L14137) — Создать `bsync` по заданной корреляционной последовательности.
- [`audio\dsp\bsync_cccf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L20420) — Создать двоичный синхронизатор по m-последовательности.
- [`audio\dsp\bsync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15654) — Удалить двоичный синхронизатор и освободить всю внутреннюю память.
- [`audio\dsp\bsync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L15659) — Вывести внутренние данные объекта в `stdout`.
- [`audio\dsp\bsync_crcf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L7335) — Вычислить корреляцию входного сигнала с внутренней последовательностью.
- [`audio\dsp\bsync_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L13970) — Создать `bsync` по заданной корреляционной последовательности.
- [`audio\dsp\bsync_crcf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L20425) — Создать двоичный синхронизатор по m-последовательности.
- [`audio\dsp\bsync_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15664) — Удалить двоичный синхронизатор и освободить всю внутреннюю память.
- [`audio\dsp\bsync_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L15669) — Вывести внутренние данные объекта в `stdout`.
- [`audio\dsp\bsync_rrrf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L6778) — Вычислить корреляцию входного сигнала с внутренней последовательностью.
- [`audio\dsp\bsync_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L13975) — Создать `bsync` по заданной корреляционной последовательности.
- [`audio\dsp\bsync_rrrf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L20430) — Создать двоичный синхронизатор по m-последовательности.
- [`audio\dsp\bsync_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15674) — Удалить двоичный синхронизатор и освободить всю внутреннюю память.
- [`audio\dsp\bsync_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L15679) — Вывести внутренние данные объекта в `stdout`.
- [`audio\dsp\detector_cccf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L7583) — Пропустить отсчёт через коррелятор детектора перед демодуляцией.
- [`audio\dsp\detector_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L12782)
- [`audio\dsp\detector_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15944) — Удалить детектор перед демодуляцией.
- [`audio\dsp\detector_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L15949) — Вывести внутреннее состояние детектора перед демодуляцией.
- [`audio\dsp\detector_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L15954) — Сбросить внутреннее состояние детектора перед демодуляцией.
- [`audio\dsp\presync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L12815) — Создать синхронизатор перед демодуляцией по внешней последовательности.
- [`audio\dsp\presync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18139) — Удалить синхронизатор перед демодуляцией и освободить всю внутреннюю память.
- [`audio\dsp\presync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9545) — Вычислить корреляцию исходной последовательности с внутренним входным буфером.
- [`audio\dsp\presync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L18144) — Вывести внутреннее состояние синхронизатора перед демодуляцией.
- [`audio\dsp\presync_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L19883) — Добавить отсчёт в синхронизатор перед демодуляцией.
- [`audio\dsp\presync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L18149) — Сбросить внутреннее состояние синхронизатора перед демодуляцией.
- [`audio\dsp\qdetector_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L18154) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\qdetector_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L12676) — Создать детектор с произвольной последовательностью.
- [`audio\dsp\qdetector_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L12849) — Создать детектор по последовательности символов с внутренним линейным интерполятором.
- [`audio\dsp\qdetector_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18159) — Удалить синхронизатор и освободить всю внутреннюю память.
- [`audio\dsp\qdetector_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L19888) — Найти последовательность детектором и вернуть указатель на выровненные буферизованные отсчёты.
- [`audio\dsp\qdetector_cccf_get_buf_len`](../../docs/core_catalog/bindings/audio.lm2#L18164) — Получить длину выходного буфера после обнаружения.
- [`audio\dsp\qdetector_cccf_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L18169) — Получить оценку смещения частоты несущей обнаруженного кадра.
- [`audio\dsp\qdetector_cccf_get_gamma`](../../docs/core_catalog/bindings/audio.lm2#L18174) — Получить усиление канала обнаруженного кадра.
- [`audio\dsp\qdetector_cccf_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L18179) — Получить оценку смещения фазы несущей обнаруженного кадра.
- [`audio\dsp\qdetector_cccf_get_range`](../../docs/core_catalog/bindings/audio.lm2#L18184) — Получить диапазон поиска смещения несущей.
- [`audio\dsp\qdetector_cccf_get_rxy`](../../docs/core_catalog/bindings/audio.lm2#L18189) — Получить выход коррелятора обнаруженного кадра.
- [`audio\dsp\qdetector_cccf_get_seq_len`](../../docs/core_catalog/bindings/audio.lm2#L18194) — Получить длину исходной последовательности.
- [`audio\dsp\qdetector_cccf_get_sequence`](../../docs/core_catalog/bindings/audio.lm2#L18199) — Получить указатель на исходную последовательность.
- [`audio\dsp\qdetector_cccf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L18204) — Получить оценку дробного временного смещения обнаруженного кадра.
- [`audio\dsp\qdetector_cccf_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L18209)
- [`audio\dsp\qdetector_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L18214) — Вывести сведения о синхронизаторе в `stdout`.
- [`audio\dsp\qdetector_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L18219) — Сбросить внутренний буфер синхронизатора.
- [`audio\dsp\qdetector_cccf_set_range`](../../docs/core_catalog/bindings/audio.lm2#L5888) — Задать диапазон поиска смещения несущей; его увеличение требует больше вычислений в `execute()`.
- [`audio\dsp\qdetector_cccf_set_range_index`](../../docs/core_catalog/bindings/audio.lm2#L7035) — Задать диапазон поиска смещения несущей по индексу смещения FFT.
- [`audio\dsp\qdetector_cccf_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L6426) — Задать порог обнаружения от `0` до `1`; подходящее начальное значение — `0.5`.
- [`audio\dsp\qdsync_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L18224) — Рекурсивно скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\qdsync_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L12833) — Создать детектор с произвольной последовательностью.
- [`audio\dsp\qdsync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18229) — Удалить синхронизатор и освободить всю внутреннюю память.
- [`audio\dsp\qdsync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9801) — Обработать блок отсчётов.
- [`audio\dsp\qdsync_cccf_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L18234) — Получить оценку смещения частоты синхронизатора после обнаружения кадра.
- [`audio\dsp\qdsync_cccf_get_gamma`](../../docs/core_catalog/bindings/audio.lm2#L18239) — Получить усиление канала синхронизатора после обнаружения кадра.
- [`audio\dsp\qdsync_cccf_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L18244) — Получить оценку фазового смещения синхронизатора после обнаружения кадра.
- [`audio\dsp\qdsync_cccf_get_range`](../../docs/core_catalog/bindings/audio.lm2#L18249) — Получить диапазон поиска смещения несущей.
- [`audio\dsp\qdsync_cccf_get_rxy`](../../docs/core_catalog/bindings/audio.lm2#L18254) — Получить выход коррелятора синхронизатора после обнаружения кадра.
- [`audio\dsp\qdsync_cccf_get_seq_len`](../../docs/core_catalog/bindings/audio.lm2#L18259) — Получить длину исходной последовательности.
- [`audio\dsp\qdsync_cccf_get_sequence`](../../docs/core_catalog/bindings/audio.lm2#L18264) — Получить указатель на исходную последовательность.
- [`audio\dsp\qdsync_cccf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L18269) — Получить дробное временное смещение синхронизатора после обнаружения кадра.
- [`audio\dsp\qdsync_cccf_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L18274)
- [`audio\dsp\qdsync_cccf_is_detected`](../../docs/core_catalog/bindings/audio.lm2#L18279)
- [`audio\dsp\qdsync_cccf_is_open`](../../docs/core_catalog/bindings/audio.lm2#L18284)
- [`audio\dsp\qdsync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L18289) — Вывести сведения о синхронизаторе в `stdout`.
- [`audio\dsp\qdsync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L18294) — Сбросить внутренний буфер синхронизатора.
- [`audio\dsp\qdsync_cccf_set_buf_len`](../../docs/core_catalog/bindings/audio.lm2#L10112) — Задать размер буфера callback — число символов, передаваемых при каждом вызове.
- [`audio\dsp\qdsync_cccf_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L7253) — Задать пользовательский callback.
- [`audio\dsp\qdsync_cccf_set_context`](../../docs/core_catalog/bindings/audio.lm2#L7779) — Задать пользовательское значение контекста.
- [`audio\dsp\qdsync_cccf_set_range`](../../docs/core_catalog/bindings/audio.lm2#L5893) — Задать диапазон поиска смещения несущей.
- [`audio\dsp\qdsync_cccf_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L6431)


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

- [`audio\dsp\channel_cccf_add_carrier_offset`](../../docs/core_catalog/bindings/audio.lm2#L6582) — Добавить смещение несущей канала.
- [`audio\dsp\channel_cccf_add_multipath`](../../docs/core_catalog/bindings/audio.lm2#L9840) — Добавить многолучевые искажения канала.
- [`audio\dsp\channel_cccf_add_shadowing`](../../docs/core_catalog/bindings/audio.lm2#L6623) — Добавить медленно меняющееся затенение канала.
- [`audio\dsp\channel_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L15784) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\channel_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L14827) — Создать модель канала с параметрами по умолчанию.
- [`audio\dsp\channel_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15789) — Удалить модель канала и освободить всю внутреннюю память.
- [`audio\dsp\channel_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L7340) — Применить искажения канала к одному входному отсчёту.
- [`audio\dsp\channel_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9281) — Применить искажения канала к блоку отсчётов.
- [`audio\dsp\channel_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L15794) — Вывести внутренние данные модели канала в стандартный вывод.
- [`audio\dsp\tvmpch_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L19554) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\tvmpch_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L13577) — Создать изменяющуюся во времени модель многолучевого канала с заданными числом коэффициентов, их стандартным отклонением и временем когерентности.
- [`audio\dsp\tvmpch_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L19559) — Удалить модель канала и освободить всю внутреннюю память.
- [`audio\dsp\tvmpch_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9249)
- [`audio\dsp\tvmpch_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9366) — Применить искажения канала к блоку отсчётов.
- [`audio\dsp\tvmpch_cccf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L7455) — Обработать один отсчёт фильтром; эквивалентно `push()` и `execute()`.
- [`audio\dsp\tvmpch_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L19564) — Вывести внутренние данные модели канала в стандартный вывод.
- [`audio\dsp\tvmpch_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L19903) — Добавить отсчёт в эмулятор.
- [`audio\dsp\tvmpch_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L19569) — Сбросить состояние канала и очистить внутренние буферы.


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

- [`audio\dsp\eqlms_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L16119) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\eqlms_cccf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L9126) — Скопировать внутренние коэффициенты во внешний буфер.
- [`audio\dsp\eqlms_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L12655) — Создать LMS-эквалайзер с внешними начальными коэффициентами.
- [`audio\dsp\eqlms_cccf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L13472) — Создать LMS-эквалайзер, инициализированный фильтром нижних частот.
- [`audio\dsp\eqlms_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L5366) — Создать LMS-эквалайзер с начальными коэффициентами корневого фильтра Nyquist.
- [`audio\dsp\eqlms_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16124) — Удалить эквалайзер и освободить всю внутреннюю память.
- [`audio\dsp\eqlms_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9184) — Вычислить и вернуть внутреннее скалярное произведение.
- [`audio\dsp\eqlms_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L10556) — Обработать блок алгоритмом постоянного модуля с децимацией по `_k` отсчётов.
- [`audio\dsp\eqlms_cccf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L16129) — Получить скорость обучения эквалайзера.
- [`audio\dsp\eqlms_cccf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L16134) — Получить указатель на массив коэффициентов.
- [`audio\dsp\eqlms_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L16139) — Получить длину эквалайзера — число внутренних коэффициентов.
- [`audio\dsp\eqlms_cccf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L9131) — Получить внутренние коэффициенты эквалайзера.
- [`audio\dsp\eqlms_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L16144) — Вывести внутреннее состояние эквалайзера.
- [`audio\dsp\eqlms_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L19838) — Добавить отсчёт во внутренний буфер эквалайзера.
- [`audio\dsp\eqlms_cccf_push_block`](../../docs/core_catalog/bindings/audio.lm2#L9921) — Добавить блок отсчётов во внутренний буфер эквалайзера.
- [`audio\dsp\eqlms_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L9852) — Пересоздать LMS-эквалайзер с внешними начальными коэффициентами.
- [`audio\dsp\eqlms_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16149) — Сбросить эквалайзер и очистить внутреннее состояние.
- [`audio\dsp\eqlms_cccf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L6105) — Задать скорость обучения эквалайзера.
- [`audio\dsp\eqlms_cccf_step`](../../docs/core_catalog/bindings/audio.lm2#L19671) — Выполнить один цикл обучения эквалайзера.
- [`audio\dsp\eqlms_cccf_step_blind`](../../docs/core_catalog/bindings/audio.lm2#L19687) — Выполнить один цикл слепого обучения эквалайзера.
- [`audio\dsp\eqlms_cccf_train`](../../docs/core_catalog/bindings/audio.lm2#L9463) — Обучить эквалайзер на группе отсчётов.
- [`audio\dsp\eqlms_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L16154) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\eqlms_rrrf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L8141) — Скопировать внутренние коэффициенты во внешний буфер.
- [`audio\dsp\eqlms_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L11285) — Создать LMS-эквалайзер с внешними начальными коэффициентами.
- [`audio\dsp\eqlms_rrrf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L13477) — Создать LMS-эквалайзер, инициализированный фильтром нижних частот.
- [`audio\dsp\eqlms_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L5371) — Создать LMS-эквалайзер с начальными коэффициентами корневого фильтра Nyquist.
- [`audio\dsp\eqlms_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16159) — Удалить эквалайзер и освободить всю внутреннюю память.
- [`audio\dsp\eqlms_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L8162) — Вычислить и вернуть внутреннее скалярное произведение.
- [`audio\dsp\eqlms_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L10466) — Обработать блок алгоритмом постоянного модуля с децимацией по `_k` отсчётов.
- [`audio\dsp\eqlms_rrrf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L16164) — Получить скорость обучения эквалайзера.
- [`audio\dsp\eqlms_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L16169) — Получить указатель на массив коэффициентов.
- [`audio\dsp\eqlms_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L16174) — Получить длину эквалайзера — число внутренних коэффициентов.
- [`audio\dsp\eqlms_rrrf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L8146) — Получить внутренние коэффициенты эквалайзера.
- [`audio\dsp\eqlms_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L16179) — Вывести внутреннее состояние эквалайзера.
- [`audio\dsp\eqlms_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L6484) — Добавить отсчёт во внутренний буфер эквалайзера.
- [`audio\dsp\eqlms_rrrf_push_block`](../../docs/core_catalog/bindings/audio.lm2#L8923) — Добавить блок отсчётов во внутренний буфер эквалайзера.
- [`audio\dsp\eqlms_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L8844) — Пересоздать LMS-эквалайзер с внешними начальными коэффициентами.
- [`audio\dsp\eqlms_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16184) — Сбросить эквалайзер и очистить внутреннее состояние.
- [`audio\dsp\eqlms_rrrf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L6110) — Задать скорость обучения эквалайзера.
- [`audio\dsp\eqlms_rrrf_step`](../../docs/core_catalog/bindings/audio.lm2#L6565) — Выполнить один цикл обучения эквалайзера.
- [`audio\dsp\eqlms_rrrf_step_blind`](../../docs/core_catalog/bindings/audio.lm2#L5762) — Выполнить один цикл слепого обучения эквалайзера.
- [`audio\dsp\eqlms_rrrf_train`](../../docs/core_catalog/bindings/audio.lm2#L8370) — Обучить эквалайзер на группе отсчётов.
- [`audio\dsp\eqrls_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L16189) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\eqrls_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L12660) — Создать RLS-эквалайзер с внешними начальными коэффициентами.
- [`audio\dsp\eqrls_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16194) — Удалить эквалайзер и освободить всю внутреннюю память.
- [`audio\dsp\eqrls_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9189) — Вычислить и вернуть внутреннее скалярное произведение.
- [`audio\dsp\eqrls_cccf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L16199) — Получить скорость обучения эквалайзера.
- [`audio\dsp\eqrls_cccf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L9136) — Получить внутренние коэффициенты эквалайзера.
- [`audio\dsp\eqrls_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L16204) — Вывести внутреннее состояние эквалайзера.
- [`audio\dsp\eqrls_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L19843) — Добавить отсчёт во внутренний буфер эквалайзера.
- [`audio\dsp\eqrls_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L9857) — Пересоздать эквалайзер с внешними начальными коэффициентами.
- [`audio\dsp\eqrls_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16209) — Сбросить эквалайзер и очистить внутреннее состояние.
- [`audio\dsp\eqrls_cccf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L6121) — Задать скорость обучения эквалайзера.
- [`audio\dsp\eqrls_cccf_step`](../../docs/core_catalog/bindings/audio.lm2#L19676) — Выполнить один цикл обучения эквалайзера.
- [`audio\dsp\eqrls_cccf_train`](../../docs/core_catalog/bindings/audio.lm2#L9468) — Обучить эквалайзер на группе отсчётов.
- [`audio\dsp\eqrls_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L16214) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\eqrls_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L11290) — Создать RLS-эквалайзер с внешними начальными коэффициентами.
- [`audio\dsp\eqrls_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16219) — Удалить эквалайзер и освободить всю внутреннюю память.
- [`audio\dsp\eqrls_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L8167) — Вычислить и вернуть внутреннее скалярное произведение.
- [`audio\dsp\eqrls_rrrf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L16224) — Получить скорость обучения эквалайзера.
- [`audio\dsp\eqrls_rrrf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L8151) — Получить внутренние коэффициенты эквалайзера.
- [`audio\dsp\eqrls_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L16229) — Вывести внутреннее состояние эквалайзера.
- [`audio\dsp\eqrls_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L6489) — Добавить отсчёт во внутренний буфер эквалайзера.
- [`audio\dsp\eqrls_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L8849) — Пересоздать эквалайзер с внешними начальными коэффициентами.
- [`audio\dsp\eqrls_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16234) — Сбросить эквалайзер и очистить внутреннее состояние.
- [`audio\dsp\eqrls_rrrf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L6126) — Задать скорость обучения эквалайзера.
- [`audio\dsp\eqrls_rrrf_step`](../../docs/core_catalog/bindings/audio.lm2#L6570) — Выполнить один цикл обучения эквалайзера.
- [`audio\dsp\eqrls_rrrf_train`](../../docs/core_catalog/bindings/audio.lm2#L8375) — Обучить эквалайзер на группе отсчётов.


<a id="family-dsp-pilot"></a>
### Пилотные символы

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_payload_len`, `_pilot_spacing` | Число полезных символов и шаг pilot-символов. |
| `_payload`, `_frame` | Полезные символы и кадр с pilot; генератор вставляет pilot, синхронизатор восстанавливает полезные символы. |

- [`audio\dsp\qpilot_num_pilots`](../../docs/core_catalog/bindings/audio.lm2#L20894) — Получить число пилотных символов кадра.
- [`audio\dsp\qpilotgen_copy`](../../docs/core_catalog/bindings/audio.lm2#L18359) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\qpilotgen_create`](../../docs/core_catalog/bindings/audio.lm2#L20899) — Создать кодировщик пакетов.
- [`audio\dsp\qpilotgen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18364) — Удалить объект и освободить всю внутреннюю память.
- [`audio\dsp\qpilotgen_execute`](../../docs/core_catalog/bindings/audio.lm2#L9594) — Вставить пилотные символы во входную последовательность.
- [`audio\dsp\qpilotgen_print`](../../docs/core_catalog/bindings/audio.lm2#L18374) — Вывести сведения о генераторе пакетов в `stdout`.
- [`audio\dsp\qpilotgen_recreate`](../../docs/core_catalog/bindings/audio.lm2#L10737) — Пересоздать кодировщик пакетов.
- [`audio\dsp\qpilotgen_reset`](../../docs/core_catalog/bindings/audio.lm2#L18379) — Вернуть генератор пакетов в исходное состояние.
- [`audio\dsp\qpilotsync_copy`](../../docs/core_catalog/bindings/audio.lm2#L18384) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\qpilotsync_create`](../../docs/core_catalog/bindings/audio.lm2#L20904)
- [`audio\dsp\qpilotsync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18389) — Удалить объект и освободить всю внутреннюю память.
- [`audio\dsp\qpilotsync_execute`](../../docs/core_catalog/bindings/audio.lm2#L9582) — Восстановить символы принятого кадра.
- [`audio\dsp\qpilotsync_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L18394) — Получить оценку смещения частоты несущей в радианах на отсчёт.
- [`audio\dsp\qpilotsync_get_evm`](../../docs/core_catalog/bindings/audio.lm2#L18399) — Получить оценку модуля вектора ошибки в децибелах.
- [`audio\dsp\qpilotsync_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L18409) — Получить линейную оценку усиления сигнала.
- [`audio\dsp\qpilotsync_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L18414) — Получить оценку смещения фазы несущей в радианах.
- [`audio\dsp\qpilotsync_print`](../../docs/core_catalog/bindings/audio.lm2#L18419) — Вывести сведения о генераторе пакетов в `stdout`.
- [`audio\dsp\qpilotsync_recreate`](../../docs/core_catalog/bindings/audio.lm2#L10742)
- [`audio\dsp\qpilotsync_reset`](../../docs/core_catalog/bindings/audio.lm2#L18424) — Вернуть синхронизатор пакетов в исходное состояние.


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

- [`audio\dsp\symsync_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L19289) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\symsync_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L14650) — Создать синхронизатор с внешними коэффициентами.
- [`audio\dsp\symsync_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L14535) — Создать символьный синхронизатор на интерполирующем фильтре Kaiser.
- [`audio\dsp\symsync_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L5454) — Создать символьный синхронизатор по корневому прототипу Nyquist.
- [`audio\dsp\symsync_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L19294) — Удалить символьный синхронизатор и освободить всю внутреннюю память.
- [`audio\dsp\symsync_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9401) — Синхронизировать входной массив данных.
- [`audio\dsp\symsync_crcf_get_del`](../../docs/core_catalog/bindings/audio.lm2#L19299) — Получить внутренний размер шага синхронизатора.
- [`audio\dsp\symsync_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L19304) — Получить внутреннее отношение частот ресемплинга синхронизатора.
- [`audio\dsp\symsync_crcf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L19309)
- [`audio\dsp\symsync_crcf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L19314) — Получить состояние фиксации петли символьной синхронизации: `1` — зафиксирована, `0` — свободна.
- [`audio\dsp\symsync_crcf_lock`](../../docs/core_catalog/bindings/audio.lm2#L19319) — Зафиксировать петлю управления символьного синхронизатора.
- [`audio\dsp\symsync_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L19324) — Вывести параметры символьного синхронизатора в `stdout`.
- [`audio\dsp\symsync_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L19329) — Сбросить внутреннее состояние символьного синхронизатора.
- [`audio\dsp\symsync_crcf_set_del`](../../docs/core_catalog/bindings/audio.lm2#L5773) — Задать внутренний размер шага синхронизатора.
- [`audio\dsp\symsync_crcf_set_lf_bw`](../../docs/core_catalog/bindings/audio.lm2#L5704)
- [`audio\dsp\symsync_crcf_set_output_rate`](../../docs/core_catalog/bindings/audio.lm2#L10150) — Задать число выходных отсчётов синхронизатора на символ.
- [`audio\dsp\symsync_crcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L6230) — Задать внутреннее отношение частот ресемплинга синхронизатора.
- [`audio\dsp\symsync_crcf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L19334) — Снять фиксацию петли управления символьного синхронизатора.
- [`audio\dsp\symsync_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L19339) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\symsync_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L14655) — Создать синхронизатор с внешними коэффициентами.
- [`audio\dsp\symsync_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L14540) — Создать символьный синхронизатор на интерполирующем фильтре Kaiser.
- [`audio\dsp\symsync_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L5459) — Создать символьный синхронизатор по корневому прототипу Nyquist.
- [`audio\dsp\symsync_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L19344) — Удалить символьный синхронизатор и освободить всю внутреннюю память.
- [`audio\dsp\symsync_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L8755) — Синхронизировать входной массив данных.
- [`audio\dsp\symsync_rrrf_get_del`](../../docs/core_catalog/bindings/audio.lm2#L19349) — Получить внутренний размер шага синхронизатора.
- [`audio\dsp\symsync_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L19354) — Получить внутреннее отношение частот ресемплинга синхронизатора.
- [`audio\dsp\symsync_rrrf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L19359)
- [`audio\dsp\symsync_rrrf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L19364) — Получить состояние фиксации петли символьной синхронизации: `1` — зафиксирована, `0` — свободна.
- [`audio\dsp\symsync_rrrf_lock`](../../docs/core_catalog/bindings/audio.lm2#L19369) — Зафиксировать петлю управления символьного синхронизатора.
- [`audio\dsp\symsync_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L19374) — Вывести параметры символьного синхронизатора в `stdout`.
- [`audio\dsp\symsync_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L19379) — Сбросить внутреннее состояние символьного синхронизатора.
- [`audio\dsp\symsync_rrrf_set_del`](../../docs/core_catalog/bindings/audio.lm2#L5778) — Задать внутренний размер шага синхронизатора.
- [`audio\dsp\symsync_rrrf_set_lf_bw`](../../docs/core_catalog/bindings/audio.lm2#L5709)
- [`audio\dsp\symsync_rrrf_set_output_rate`](../../docs/core_catalog/bindings/audio.lm2#L10155) — Задать число выходных отсчётов синхронизатора на символ.
- [`audio\dsp\symsync_rrrf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L6235) — Задать внутреннее отношение частот ресемплинга синхронизатора.
- [`audio\dsp\symsync_rrrf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L19384) — Снять фиксацию петли управления символьного синхронизатора.


<a id="family-dsp-symtrack"></a>
### Отслеживание символов

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_ftype`, `_k`, `_m`, `_beta` | Тип прототипа; в импульсных фильтрах `_k` — отсчётов на символ, `_m` — задержка в символах, `_beta` — roll-off, `_dt`/`_mu` — дробное смещение отсчёта. |
| `_ms` | Схема модуляции для слежения за символами. |
| `_x`, `_nx`, `_y`, `_ny` | Входной сигнал, его длина, выходные символы и фактическое число выходов. |
| `_dphi`, `_phi`, `_bw` | Оценки частотной/фазовой ошибки и полоса контура слежения. |

- [`audio\dsp\symtrack_cccf_adjust_frequency`](../../docs/core_catalog/bindings/audio.lm2#L5857) — Скорректировать частоту внутреннего NCO.
- [`audio\dsp\symtrack_cccf_adjust_phase`](../../docs/core_catalog/bindings/audio.lm2#L6163) — Скорректировать фазу внутреннего NCO.
- [`audio\dsp\symtrack_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L5415) — Создать устройство слежения за символами с заданными параметрами.
- [`audio\dsp\symtrack_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L14962) — Создать устройство слежения за символами с параметрами по умолчанию.
- [`audio\dsp\symtrack_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L19389) — Удалить устройство слежения за символами и освободить всю внутреннюю память.
- [`audio\dsp\symtrack_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L7312) — Синхронизировать один входной отсчёт.
- [`audio\dsp\symtrack_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9406) — Синхронизировать входной массив данных.
- [`audio\dsp\symtrack_cccf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L19394) — Получить внутреннюю ширину полосы `symtrack`.
- [`audio\dsp\symtrack_cccf_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L19399) — Получить коэффициент избыточной полосы фильтра `symtrack`.
- [`audio\dsp\symtrack_cccf_get_ftype`](../../docs/core_catalog/bindings/audio.lm2#L19404) — Получить тип фильтра `symtrack`.
- [`audio\dsp\symtrack_cccf_get_k`](../../docs/core_catalog/bindings/audio.lm2#L19409) — Получить число отсчётов на символ `symtrack`.
- [`audio\dsp\symtrack_cccf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L19414) — Получить полудлину фильтра `symtrack` в символах.
- [`audio\dsp\symtrack_cccf_get_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L19419) — Получить схему модуляции `symtrack`.
- [`audio\dsp\symtrack_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L19424) — Вывести параметры устройства слежения за символами.
- [`audio\dsp\symtrack_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L19429) — Сбросить внутреннее состояние устройства слежения за символами.
- [`audio\dsp\symtrack_cccf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L5730) — Задать внутреннюю ширину полосы `symtrack`.
- [`audio\dsp\symtrack_cccf_set_eq_cm`](../../docs/core_catalog/bindings/audio.lm2#L19434) — Выбрать эквализацию `symtrack` по постоянному модулю, используемую по умолчанию.
- [`audio\dsp\symtrack_cccf_set_eq_dd`](../../docs/core_catalog/bindings/audio.lm2#L19439) — Выбрать эквализацию `symtrack` по принятым решениям.
- [`audio\dsp\symtrack_cccf_set_eq_off`](../../docs/core_catalog/bindings/audio.lm2#L19444)
- [`audio\dsp\symtrack_cccf_set_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L7056) — Задать схему модуляции `symtrack`.
- [`audio\dsp\symtrack_rrrf_adjust_frequency`](../../docs/core_catalog/bindings/audio.lm2#L5862) — Скорректировать частоту внутреннего NCO.
- [`audio\dsp\symtrack_rrrf_adjust_phase`](../../docs/core_catalog/bindings/audio.lm2#L6168) — Скорректировать фазу внутреннего NCO.
- [`audio\dsp\symtrack_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L5420) — Создать устройство слежения за символами с заданными параметрами.
- [`audio\dsp\symtrack_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L14967) — Создать устройство слежения за символами с параметрами по умолчанию.
- [`audio\dsp\symtrack_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L19449) — Удалить устройство слежения за символами и освободить всю внутреннюю память.
- [`audio\dsp\symtrack_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L6863) — Синхронизировать один входной отсчёт.
- [`audio\dsp\symtrack_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L8760) — Синхронизировать входной массив данных.
- [`audio\dsp\symtrack_rrrf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L19454) — Получить внутреннюю ширину полосы `symtrack`.
- [`audio\dsp\symtrack_rrrf_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L19459) — Получить коэффициент избыточной полосы фильтра `symtrack`.
- [`audio\dsp\symtrack_rrrf_get_ftype`](../../docs/core_catalog/bindings/audio.lm2#L19464) — Получить тип фильтра `symtrack`.
- [`audio\dsp\symtrack_rrrf_get_k`](../../docs/core_catalog/bindings/audio.lm2#L19469) — Получить число отсчётов на символ `symtrack`.
- [`audio\dsp\symtrack_rrrf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L19474) — Получить полудлину фильтра `symtrack` в символах.
- [`audio\dsp\symtrack_rrrf_get_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L19479) — Получить схему модуляции `symtrack`.
- [`audio\dsp\symtrack_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L19484) — Вывести параметры устройства слежения за символами.
- [`audio\dsp\symtrack_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L19489) — Сбросить внутреннее состояние устройства слежения за символами.
- [`audio\dsp\symtrack_rrrf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L5735) — Задать внутреннюю ширину полосы `symtrack`.
- [`audio\dsp\symtrack_rrrf_set_eq_cm`](../../docs/core_catalog/bindings/audio.lm2#L19494) — Выбрать эквализацию `symtrack` по постоянному модулю, используемую по умолчанию.
- [`audio\dsp\symtrack_rrrf_set_eq_dd`](../../docs/core_catalog/bindings/audio.lm2#L19499) — Выбрать эквализацию `symtrack` по принятым решениям.
- [`audio\dsp\symtrack_rrrf_set_eq_off`](../../docs/core_catalog/bindings/audio.lm2#L19504)
- [`audio\dsp\symtrack_rrrf_set_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L7061) — Задать схему модуляции `symtrack`.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
