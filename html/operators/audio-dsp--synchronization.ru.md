# Синхронизация и оценка канала

Синхронизация и оценка канала — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Синхронизация восстанавливает время символов, частоту и фазу по принятому потоку. Детекторы ищут известную последовательность, эквалайзеры компенсируют канал, а отслеживающие объекты обновляют оценки по мере поступления отсчётов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L5157) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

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

- [`audio\dsp\bpresync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L46181) — Создать синхронизатор перед демодуляцией по внешней последовательности.
- [`audio\dsp\bpresync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46182) — Удалить синхронизатор перед демодуляцией и освободить всю внутреннюю память.
- [`audio\dsp\bpresync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46183) — Вычислить корреляцию исходной последовательности с внутренним входным буфером.
- [`audio\dsp\bpresync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L46184) — Вывести внутреннее состояние синхронизатора перед демодуляцией.
- [`audio\dsp\bpresync_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L46185) — Добавить отсчёт в синхронизатор перед демодуляцией.
- [`audio\dsp\bpresync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46186) — Сбросить внутреннее состояние синхронизатора перед демодуляцией.
- [`audio\dsp\bsync_cccf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L46202) — Вычислить корреляцию входного сигнала с внутренней последовательностью.
- [`audio\dsp\bsync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L46203) — Создать `bsync` по заданной корреляционной последовательности.
- [`audio\dsp\bsync_cccf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L46204) — Создать двоичный синхронизатор по m-последовательности.
- [`audio\dsp\bsync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46205) — Удалить двоичный синхронизатор и освободить всю внутреннюю память.
- [`audio\dsp\bsync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L46206) — Вывести внутренние данные объекта в `stdout`.
- [`audio\dsp\bsync_crcf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L46207) — Вычислить корреляцию входного сигнала с внутренней последовательностью.
- [`audio\dsp\bsync_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L46208) — Создать `bsync` по заданной корреляционной последовательности.
- [`audio\dsp\bsync_crcf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L46209) — Создать двоичный синхронизатор по m-последовательности.
- [`audio\dsp\bsync_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46210) — Удалить двоичный синхронизатор и освободить всю внутреннюю память.
- [`audio\dsp\bsync_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L46211) — Вывести внутренние данные объекта в `stdout`.
- [`audio\dsp\bsync_rrrf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L46212) — Вычислить корреляцию входного сигнала с внутренней последовательностью.
- [`audio\dsp\bsync_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L46213) — Создать `bsync` по заданной корреляционной последовательности.
- [`audio\dsp\bsync_rrrf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L46214) — Создать двоичный синхронизатор по m-последовательности.
- [`audio\dsp\bsync_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46215) — Удалить двоичный синхронизатор и освободить всю внутреннюю память.
- [`audio\dsp\bsync_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L46216) — Вывести внутренние данные объекта в `stdout`.
- [`audio\dsp\detector_cccf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L46339) — Пропустить отсчёт через коррелятор детектора перед демодуляцией.
- [`audio\dsp\detector_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L46340)
- [`audio\dsp\detector_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46341) — Удалить детектор перед демодуляцией.
- [`audio\dsp\detector_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L46342) — Вывести внутреннее состояние детектора перед демодуляцией.
- [`audio\dsp\detector_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46343) — Сбросить внутреннее состояние детектора перед демодуляцией.
- [`audio\dsp\presync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L47812) — Создать синхронизатор перед демодуляцией по внешней последовательности.
- [`audio\dsp\presync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47813) — Удалить синхронизатор перед демодуляцией и освободить всю внутреннюю память.
- [`audio\dsp\presync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47814) — Вычислить корреляцию исходной последовательности с внутренним входным буфером.
- [`audio\dsp\presync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L47815) — Вывести внутреннее состояние синхронизатора перед демодуляцией.
- [`audio\dsp\presync_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L47816) — Добавить отсчёт в синхронизатор перед демодуляцией.
- [`audio\dsp\presync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47817) — Сбросить внутреннее состояние синхронизатора перед демодуляцией.
- [`audio\dsp\qdetector_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47818) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\qdetector_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L47819) — Создать детектор с произвольной последовательностью.
- [`audio\dsp\qdetector_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L47822) — Создать детектор по последовательности символов с внутренним линейным интерполятором.
- [`audio\dsp\qdetector_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47823) — Удалить синхронизатор и освободить всю внутреннюю память.
- [`audio\dsp\qdetector_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47824) — Найти последовательность детектором и вернуть указатель на выровненные буферизованные отсчёты.
- [`audio\dsp\qdetector_cccf_get_buf_len`](../../docs/core_catalog/bindings/audio.lm2#L47825) — Получить длину выходного буфера после обнаружения.
- [`audio\dsp\qdetector_cccf_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L47826) — Получить оценку смещения частоты несущей обнаруженного кадра.
- [`audio\dsp\qdetector_cccf_get_gamma`](../../docs/core_catalog/bindings/audio.lm2#L47827) — Получить усиление канала обнаруженного кадра.
- [`audio\dsp\qdetector_cccf_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L47828) — Получить оценку смещения фазы несущей обнаруженного кадра.
- [`audio\dsp\qdetector_cccf_get_range`](../../docs/core_catalog/bindings/audio.lm2#L47829) — Получить диапазон поиска смещения несущей.
- [`audio\dsp\qdetector_cccf_get_rxy`](../../docs/core_catalog/bindings/audio.lm2#L47830) — Получить выход коррелятора обнаруженного кадра.
- [`audio\dsp\qdetector_cccf_get_seq_len`](../../docs/core_catalog/bindings/audio.lm2#L47831) — Получить длину исходной последовательности.
- [`audio\dsp\qdetector_cccf_get_sequence`](../../docs/core_catalog/bindings/audio.lm2#L47832) — Получить указатель на исходную последовательность.
- [`audio\dsp\qdetector_cccf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L47833) — Получить оценку дробного временного смещения обнаруженного кадра.
- [`audio\dsp\qdetector_cccf_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L47834)
- [`audio\dsp\qdetector_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L47835) — Вывести сведения о синхронизаторе в `stdout`.
- [`audio\dsp\qdetector_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47836) — Сбросить внутренний буфер синхронизатора.
- [`audio\dsp\qdetector_cccf_set_range`](../../docs/core_catalog/bindings/audio.lm2#L47837) — Задать диапазон поиска смещения несущей; его увеличение требует больше вычислений в `execute()`.
- [`audio\dsp\qdetector_cccf_set_range_index`](../../docs/core_catalog/bindings/audio.lm2#L47838) — Задать диапазон поиска смещения несущей по индексу смещения FFT.
- [`audio\dsp\qdetector_cccf_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L47839) — Задать порог обнаружения от `0` до `1`; подходящее начальное значение — `0.5`.
- [`audio\dsp\qdsync_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47840) — Рекурсивно скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\qdsync_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L47842) — Создать детектор с произвольной последовательностью.
- [`audio\dsp\qdsync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47843) — Удалить синхронизатор и освободить всю внутреннюю память.
- [`audio\dsp\qdsync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47844) — Обработать блок отсчётов.
- [`audio\dsp\qdsync_cccf_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L47845) — Получить оценку смещения частоты синхронизатора после обнаружения кадра.
- [`audio\dsp\qdsync_cccf_get_gamma`](../../docs/core_catalog/bindings/audio.lm2#L47846) — Получить усиление канала синхронизатора после обнаружения кадра.
- [`audio\dsp\qdsync_cccf_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L47847) — Получить оценку фазового смещения синхронизатора после обнаружения кадра.
- [`audio\dsp\qdsync_cccf_get_range`](../../docs/core_catalog/bindings/audio.lm2#L47848) — Получить диапазон поиска смещения несущей.
- [`audio\dsp\qdsync_cccf_get_rxy`](../../docs/core_catalog/bindings/audio.lm2#L47849) — Получить выход коррелятора синхронизатора после обнаружения кадра.
- [`audio\dsp\qdsync_cccf_get_seq_len`](../../docs/core_catalog/bindings/audio.lm2#L47850) — Получить длину исходной последовательности.
- [`audio\dsp\qdsync_cccf_get_sequence`](../../docs/core_catalog/bindings/audio.lm2#L47851) — Получить указатель на исходную последовательность.
- [`audio\dsp\qdsync_cccf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L47852) — Получить дробное временное смещение синхронизатора после обнаружения кадра.
- [`audio\dsp\qdsync_cccf_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L47853)
- [`audio\dsp\qdsync_cccf_is_detected`](../../docs/core_catalog/bindings/audio.lm2#L47854)
- [`audio\dsp\qdsync_cccf_is_open`](../../docs/core_catalog/bindings/audio.lm2#L47855)
- [`audio\dsp\qdsync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L47856) — Вывести сведения о синхронизаторе в `stdout`.
- [`audio\dsp\qdsync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47857) — Сбросить внутренний буфер синхронизатора.
- [`audio\dsp\qdsync_cccf_set_buf_len`](../../docs/core_catalog/bindings/audio.lm2#L47858) — Задать размер буфера callback — число символов, передаваемых при каждом вызове.
- [`audio\dsp\qdsync_cccf_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L47859) — Задать пользовательский callback.
- [`audio\dsp\qdsync_cccf_set_context`](../../docs/core_catalog/bindings/audio.lm2#L47860) — Задать пользовательское значение контекста.
- [`audio\dsp\qdsync_cccf_set_range`](../../docs/core_catalog/bindings/audio.lm2#L47861) — Задать диапазон поиска смещения несущей.
- [`audio\dsp\qdsync_cccf_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L47862)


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

- [`audio\dsp\channel_cccf_add_carrier_offset`](../../docs/core_catalog/bindings/audio.lm2#L46254) — Добавить смещение несущей канала.
- [`audio\dsp\channel_cccf_add_multipath`](../../docs/core_catalog/bindings/audio.lm2#L46255) — Добавить многолучевые искажения канала.
- [`audio\dsp\channel_cccf_add_shadowing`](../../docs/core_catalog/bindings/audio.lm2#L46256) — Добавить медленно меняющееся затенение канала.
- [`audio\dsp\channel_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46257) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\channel_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L46258) — Создать модель канала с параметрами по умолчанию.
- [`audio\dsp\channel_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46259) — Удалить модель канала и освободить всю внутреннюю память.
- [`audio\dsp\channel_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46260) — Применить искажения канала к одному входному отсчёту.
- [`audio\dsp\channel_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46261) — Применить искажения канала к блоку отсчётов.
- [`audio\dsp\channel_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L46262) — Вывести внутренние данные модели канала в стандартный вывод.
- [`audio\dsp\tvmpch_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L48392) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\tvmpch_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L48393) — Создать изменяющуюся во времени модель многолучевого канала с заданными числом коэффициентов, их стандартным отклонением и временем когерентности.
- [`audio\dsp\tvmpch_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L48394) — Удалить модель канала и освободить всю внутреннюю память.
- [`audio\dsp\tvmpch_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L48395)
- [`audio\dsp\tvmpch_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L48396) — Применить искажения канала к блоку отсчётов.
- [`audio\dsp\tvmpch_cccf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L48397) — Обработать один отсчёт фильтром; эквивалентно `push()` и `execute()`.
- [`audio\dsp\tvmpch_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L48398) — Вывести внутренние данные модели канала в стандартный вывод.
- [`audio\dsp\tvmpch_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L48399) — Добавить отсчёт в эмулятор.
- [`audio\dsp\tvmpch_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L48400) — Сбросить состояние канала и очистить внутренние буферы.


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

- [`audio\dsp\eqlms_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46425) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\eqlms_cccf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L46426) — Скопировать внутренние коэффициенты во внешний буфер.
- [`audio\dsp\eqlms_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L46427) — Создать LMS-эквалайзер с внешними начальными коэффициентами.
- [`audio\dsp\eqlms_cccf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L46428) — Создать LMS-эквалайзер, инициализированный фильтром нижних частот.
- [`audio\dsp\eqlms_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L46429) — Создать LMS-эквалайзер с начальными коэффициентами корневого фильтра Nyquist.
- [`audio\dsp\eqlms_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46431) — Удалить эквалайзер и освободить всю внутреннюю память.
- [`audio\dsp\eqlms_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46432) — Вычислить и вернуть внутреннее скалярное произведение.
- [`audio\dsp\eqlms_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46433) — Обработать блок алгоритмом постоянного модуля с децимацией по `_k` отсчётов.
- [`audio\dsp\eqlms_cccf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L46434) — Получить скорость обучения эквалайзера.
- [`audio\dsp\eqlms_cccf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L46435) — Получить указатель на массив коэффициентов.
- [`audio\dsp\eqlms_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L46436) — Получить длину эквалайзера — число внутренних коэффициентов.
- [`audio\dsp\eqlms_cccf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L46437) — Получить внутренние коэффициенты эквалайзера.
- [`audio\dsp\eqlms_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L46438) — Вывести внутреннее состояние эквалайзера.
- [`audio\dsp\eqlms_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L46439) — Добавить отсчёт во внутренний буфер эквалайзера.
- [`audio\dsp\eqlms_cccf_push_block`](../../docs/core_catalog/bindings/audio.lm2#L46440) — Добавить блок отсчётов во внутренний буфер эквалайзера.
- [`audio\dsp\eqlms_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L46441) — Пересоздать LMS-эквалайзер с внешними начальными коэффициентами.
- [`audio\dsp\eqlms_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46442) — Сбросить эквалайзер и очистить внутреннее состояние.
- [`audio\dsp\eqlms_cccf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L46443) — Задать скорость обучения эквалайзера.
- [`audio\dsp\eqlms_cccf_step`](../../docs/core_catalog/bindings/audio.lm2#L46444) — Выполнить один цикл обучения эквалайзера.
- [`audio\dsp\eqlms_cccf_step_blind`](../../docs/core_catalog/bindings/audio.lm2#L46445) — Выполнить один цикл слепого обучения эквалайзера.
- [`audio\dsp\eqlms_cccf_train`](../../docs/core_catalog/bindings/audio.lm2#L46446) — Обучить эквалайзер на группе отсчётов.
- [`audio\dsp\eqlms_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46447) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\eqlms_rrrf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L46448) — Скопировать внутренние коэффициенты во внешний буфер.
- [`audio\dsp\eqlms_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L46449) — Создать LMS-эквалайзер с внешними начальными коэффициентами.
- [`audio\dsp\eqlms_rrrf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L46450) — Создать LMS-эквалайзер, инициализированный фильтром нижних частот.
- [`audio\dsp\eqlms_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L46451) — Создать LMS-эквалайзер с начальными коэффициентами корневого фильтра Nyquist.
- [`audio\dsp\eqlms_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46453) — Удалить эквалайзер и освободить всю внутреннюю память.
- [`audio\dsp\eqlms_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46454) — Вычислить и вернуть внутреннее скалярное произведение.
- [`audio\dsp\eqlms_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46455) — Обработать блок алгоритмом постоянного модуля с децимацией по `_k` отсчётов.
- [`audio\dsp\eqlms_rrrf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L46456) — Получить скорость обучения эквалайзера.
- [`audio\dsp\eqlms_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L46457) — Получить указатель на массив коэффициентов.
- [`audio\dsp\eqlms_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L46458) — Получить длину эквалайзера — число внутренних коэффициентов.
- [`audio\dsp\eqlms_rrrf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L46459) — Получить внутренние коэффициенты эквалайзера.
- [`audio\dsp\eqlms_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L46460) — Вывести внутреннее состояние эквалайзера.
- [`audio\dsp\eqlms_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L46461) — Добавить отсчёт во внутренний буфер эквалайзера.
- [`audio\dsp\eqlms_rrrf_push_block`](../../docs/core_catalog/bindings/audio.lm2#L46462) — Добавить блок отсчётов во внутренний буфер эквалайзера.
- [`audio\dsp\eqlms_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L46463) — Пересоздать LMS-эквалайзер с внешними начальными коэффициентами.
- [`audio\dsp\eqlms_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46464) — Сбросить эквалайзер и очистить внутреннее состояние.
- [`audio\dsp\eqlms_rrrf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L46465) — Задать скорость обучения эквалайзера.
- [`audio\dsp\eqlms_rrrf_step`](../../docs/core_catalog/bindings/audio.lm2#L46466) — Выполнить один цикл обучения эквалайзера.
- [`audio\dsp\eqlms_rrrf_step_blind`](../../docs/core_catalog/bindings/audio.lm2#L46467) — Выполнить один цикл слепого обучения эквалайзера.
- [`audio\dsp\eqlms_rrrf_train`](../../docs/core_catalog/bindings/audio.lm2#L46468) — Обучить эквалайзер на группе отсчётов.
- [`audio\dsp\eqrls_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46469) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\eqrls_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L46470) — Создать RLS-эквалайзер с внешними начальными коэффициентами.
- [`audio\dsp\eqrls_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46471) — Удалить эквалайзер и освободить всю внутреннюю память.
- [`audio\dsp\eqrls_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46472) — Вычислить и вернуть внутреннее скалярное произведение.
- [`audio\dsp\eqrls_cccf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L46473) — Получить скорость обучения эквалайзера.
- [`audio\dsp\eqrls_cccf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L46474) — Получить внутренние коэффициенты эквалайзера.
- [`audio\dsp\eqrls_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L46475) — Вывести внутреннее состояние эквалайзера.
- [`audio\dsp\eqrls_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L46476) — Добавить отсчёт во внутренний буфер эквалайзера.
- [`audio\dsp\eqrls_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L46477) — Пересоздать эквалайзер с внешними начальными коэффициентами.
- [`audio\dsp\eqrls_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46478) — Сбросить эквалайзер и очистить внутреннее состояние.
- [`audio\dsp\eqrls_cccf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L46479) — Задать скорость обучения эквалайзера.
- [`audio\dsp\eqrls_cccf_step`](../../docs/core_catalog/bindings/audio.lm2#L46480) — Выполнить один цикл обучения эквалайзера.
- [`audio\dsp\eqrls_cccf_train`](../../docs/core_catalog/bindings/audio.lm2#L46481) — Обучить эквалайзер на группе отсчётов.
- [`audio\dsp\eqrls_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46482) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\eqrls_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L46483) — Создать RLS-эквалайзер с внешними начальными коэффициентами.
- [`audio\dsp\eqrls_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46484) — Удалить эквалайзер и освободить всю внутреннюю память.
- [`audio\dsp\eqrls_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46485) — Вычислить и вернуть внутреннее скалярное произведение.
- [`audio\dsp\eqrls_rrrf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L46486) — Получить скорость обучения эквалайзера.
- [`audio\dsp\eqrls_rrrf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L46487) — Получить внутренние коэффициенты эквалайзера.
- [`audio\dsp\eqrls_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L46488) — Вывести внутреннее состояние эквалайзера.
- [`audio\dsp\eqrls_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L46489) — Добавить отсчёт во внутренний буфер эквалайзера.
- [`audio\dsp\eqrls_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L46490) — Пересоздать эквалайзер с внешними начальными коэффициентами.
- [`audio\dsp\eqrls_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46491) — Сбросить эквалайзер и очистить внутреннее состояние.
- [`audio\dsp\eqrls_rrrf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L46492) — Задать скорость обучения эквалайзера.
- [`audio\dsp\eqrls_rrrf_step`](../../docs/core_catalog/bindings/audio.lm2#L46493) — Выполнить один цикл обучения эквалайзера.
- [`audio\dsp\eqrls_rrrf_train`](../../docs/core_catalog/bindings/audio.lm2#L46494) — Обучить эквалайзер на группе отсчётов.


<a id="family-dsp-pilot"></a>
### Пилотные символы

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_payload_len`, `_pilot_spacing` | Число полезных символов и шаг pilot-символов. |
| `_payload`, `_frame` | Полезные символы и кадр с pilot; генератор вставляет pilot, синхронизатор восстанавливает полезные символы. |

- [`audio\dsp\qpilot_num_pilots`](../../docs/core_catalog/bindings/audio.lm2#L47892) — Получить число пилотных символов кадра.
- [`audio\dsp\qpilotgen_copy`](../../docs/core_catalog/bindings/audio.lm2#L47893) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\qpilotgen_create`](../../docs/core_catalog/bindings/audio.lm2#L47894) — Создать кодировщик пакетов.
- [`audio\dsp\qpilotgen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47895) — Удалить объект и освободить всю внутреннюю память.
- [`audio\dsp\qpilotgen_execute`](../../docs/core_catalog/bindings/audio.lm2#L47896) — Вставить пилотные символы во входную последовательность.
- [`audio\dsp\qpilotgen_print`](../../docs/core_catalog/bindings/audio.lm2#L47898) — Вывести сведения о генераторе пакетов в `stdout`.
- [`audio\dsp\qpilotgen_recreate`](../../docs/core_catalog/bindings/audio.lm2#L47899) — Пересоздать кодировщик пакетов.
- [`audio\dsp\qpilotgen_reset`](../../docs/core_catalog/bindings/audio.lm2#L47900) — Вернуть генератор пакетов в исходное состояние.
- [`audio\dsp\qpilotsync_copy`](../../docs/core_catalog/bindings/audio.lm2#L47901) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\qpilotsync_create`](../../docs/core_catalog/bindings/audio.lm2#L47902)
- [`audio\dsp\qpilotsync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47903) — Удалить объект и освободить всю внутреннюю память.
- [`audio\dsp\qpilotsync_execute`](../../docs/core_catalog/bindings/audio.lm2#L47904) — Восстановить символы принятого кадра.
- [`audio\dsp\qpilotsync_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L47905) — Получить оценку смещения частоты несущей в радианах на отсчёт.
- [`audio\dsp\qpilotsync_get_evm`](../../docs/core_catalog/bindings/audio.lm2#L47906) — Получить оценку модуля вектора ошибки в децибелах.
- [`audio\dsp\qpilotsync_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L47908) — Получить линейную оценку усиления сигнала.
- [`audio\dsp\qpilotsync_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L47909) — Получить оценку смещения фазы несущей в радианах.
- [`audio\dsp\qpilotsync_print`](../../docs/core_catalog/bindings/audio.lm2#L47910) — Вывести сведения о генераторе пакетов в `stdout`.
- [`audio\dsp\qpilotsync_recreate`](../../docs/core_catalog/bindings/audio.lm2#L47911)
- [`audio\dsp\qpilotsync_reset`](../../docs/core_catalog/bindings/audio.lm2#L47912) — Вернуть синхронизатор пакетов в исходное состояние.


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

- [`audio\dsp\symsync_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L48292) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\symsync_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L48293) — Создать синхронизатор с внешними коэффициентами.
- [`audio\dsp\symsync_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L48294) — Создать символьный синхронизатор на интерполирующем фильтре Kaiser.
- [`audio\dsp\symsync_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L48295) — Создать символьный синхронизатор по корневому прототипу Nyquist.
- [`audio\dsp\symsync_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L48296) — Удалить символьный синхронизатор и освободить всю внутреннюю память.
- [`audio\dsp\symsync_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L48297) — Синхронизировать входной массив данных.
- [`audio\dsp\symsync_crcf_get_del`](../../docs/core_catalog/bindings/audio.lm2#L48298) — Получить внутренний размер шага синхронизатора.
- [`audio\dsp\symsync_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L48299) — Получить внутреннее отношение частот ресемплинга синхронизатора.
- [`audio\dsp\symsync_crcf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L48300)
- [`audio\dsp\symsync_crcf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L48301) — Получить состояние фиксации петли символьной синхронизации: `1` — зафиксирована, `0` — свободна.
- [`audio\dsp\symsync_crcf_lock`](../../docs/core_catalog/bindings/audio.lm2#L48302) — Зафиксировать петлю управления символьного синхронизатора.
- [`audio\dsp\symsync_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L48303) — Вывести параметры символьного синхронизатора в `stdout`.
- [`audio\dsp\symsync_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L48304) — Сбросить внутреннее состояние символьного синхронизатора.
- [`audio\dsp\symsync_crcf_set_del`](../../docs/core_catalog/bindings/audio.lm2#L48305) — Задать внутренний размер шага синхронизатора.
- [`audio\dsp\symsync_crcf_set_lf_bw`](../../docs/core_catalog/bindings/audio.lm2#L48306)
- [`audio\dsp\symsync_crcf_set_output_rate`](../../docs/core_catalog/bindings/audio.lm2#L48307) — Задать число выходных отсчётов синхронизатора на символ.
- [`audio\dsp\symsync_crcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L48308) — Задать внутреннее отношение частот ресемплинга синхронизатора.
- [`audio\dsp\symsync_crcf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L48309) — Снять фиксацию петли управления символьного синхронизатора.
- [`audio\dsp\symsync_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L48310) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\symsync_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L48311) — Создать синхронизатор с внешними коэффициентами.
- [`audio\dsp\symsync_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L48312) — Создать символьный синхронизатор на интерполирующем фильтре Kaiser.
- [`audio\dsp\symsync_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L48313) — Создать символьный синхронизатор по корневому прототипу Nyquist.
- [`audio\dsp\symsync_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L48314) — Удалить символьный синхронизатор и освободить всю внутреннюю память.
- [`audio\dsp\symsync_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L48315) — Синхронизировать входной массив данных.
- [`audio\dsp\symsync_rrrf_get_del`](../../docs/core_catalog/bindings/audio.lm2#L48316) — Получить внутренний размер шага синхронизатора.
- [`audio\dsp\symsync_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L48317) — Получить внутреннее отношение частот ресемплинга синхронизатора.
- [`audio\dsp\symsync_rrrf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L48318)
- [`audio\dsp\symsync_rrrf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L48319) — Получить состояние фиксации петли символьной синхронизации: `1` — зафиксирована, `0` — свободна.
- [`audio\dsp\symsync_rrrf_lock`](../../docs/core_catalog/bindings/audio.lm2#L48320) — Зафиксировать петлю управления символьного синхронизатора.
- [`audio\dsp\symsync_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L48321) — Вывести параметры символьного синхронизатора в `stdout`.
- [`audio\dsp\symsync_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L48322) — Сбросить внутреннее состояние символьного синхронизатора.
- [`audio\dsp\symsync_rrrf_set_del`](../../docs/core_catalog/bindings/audio.lm2#L48323) — Задать внутренний размер шага синхронизатора.
- [`audio\dsp\symsync_rrrf_set_lf_bw`](../../docs/core_catalog/bindings/audio.lm2#L48324)
- [`audio\dsp\symsync_rrrf_set_output_rate`](../../docs/core_catalog/bindings/audio.lm2#L48325) — Задать число выходных отсчётов синхронизатора на символ.
- [`audio\dsp\symsync_rrrf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L48326) — Задать внутреннее отношение частот ресемплинга синхронизатора.
- [`audio\dsp\symsync_rrrf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L48327) — Снять фиксацию петли управления символьного синхронизатора.


<a id="family-dsp-symtrack"></a>
### Отслеживание символов

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_ftype`, `_k`, `_m`, `_beta` | Тип прототипа; в импульсных фильтрах `_k` — отсчётов на символ, `_m` — задержка в символах, `_beta` — roll-off, `_dt`/`_mu` — дробное смещение отсчёта. |
| `_ms` | Схема модуляции для слежения за символами. |
| `_x`, `_nx`, `_y`, `_ny` | Входной сигнал, его длина, выходные символы и фактическое число выходов. |
| `_dphi`, `_phi`, `_bw` | Оценки частотной/фазовой ошибки и полоса контура слежения. |

- [`audio\dsp\symtrack_cccf_adjust_frequency`](../../docs/core_catalog/bindings/audio.lm2#L48328) — Скорректировать частоту внутреннего NCO.
- [`audio\dsp\symtrack_cccf_adjust_phase`](../../docs/core_catalog/bindings/audio.lm2#L48329) — Скорректировать фазу внутреннего NCO.
- [`audio\dsp\symtrack_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L48330) — Создать устройство слежения за символами с заданными параметрами.
- [`audio\dsp\symtrack_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L48331) — Создать устройство слежения за символами с параметрами по умолчанию.
- [`audio\dsp\symtrack_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L48332) — Удалить устройство слежения за символами и освободить всю внутреннюю память.
- [`audio\dsp\symtrack_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L48333) — Синхронизировать один входной отсчёт.
- [`audio\dsp\symtrack_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L48334) — Синхронизировать входной массив данных.
- [`audio\dsp\symtrack_cccf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L48335) — Получить внутреннюю ширину полосы `symtrack`.
- [`audio\dsp\symtrack_cccf_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L48336) — Получить коэффициент избыточной полосы фильтра `symtrack`.
- [`audio\dsp\symtrack_cccf_get_ftype`](../../docs/core_catalog/bindings/audio.lm2#L48337) — Получить тип фильтра `symtrack`.
- [`audio\dsp\symtrack_cccf_get_k`](../../docs/core_catalog/bindings/audio.lm2#L48338) — Получить число отсчётов на символ `symtrack`.
- [`audio\dsp\symtrack_cccf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L48339) — Получить полудлину фильтра `symtrack` в символах.
- [`audio\dsp\symtrack_cccf_get_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L48340) — Получить схему модуляции `symtrack`.
- [`audio\dsp\symtrack_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L48341) — Вывести параметры устройства слежения за символами.
- [`audio\dsp\symtrack_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L48342) — Сбросить внутреннее состояние устройства слежения за символами.
- [`audio\dsp\symtrack_cccf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L48343) — Задать внутреннюю ширину полосы `symtrack`.
- [`audio\dsp\symtrack_cccf_set_eq_cm`](../../docs/core_catalog/bindings/audio.lm2#L48344) — Выбрать эквализацию `symtrack` по постоянному модулю, используемую по умолчанию.
- [`audio\dsp\symtrack_cccf_set_eq_dd`](../../docs/core_catalog/bindings/audio.lm2#L48345) — Выбрать эквализацию `symtrack` по принятым решениям.
- [`audio\dsp\symtrack_cccf_set_eq_off`](../../docs/core_catalog/bindings/audio.lm2#L48346)
- [`audio\dsp\symtrack_cccf_set_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L48347) — Задать схему модуляции `symtrack`.
- [`audio\dsp\symtrack_rrrf_adjust_frequency`](../../docs/core_catalog/bindings/audio.lm2#L48348) — Скорректировать частоту внутреннего NCO.
- [`audio\dsp\symtrack_rrrf_adjust_phase`](../../docs/core_catalog/bindings/audio.lm2#L48349) — Скорректировать фазу внутреннего NCO.
- [`audio\dsp\symtrack_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L48350) — Создать устройство слежения за символами с заданными параметрами.
- [`audio\dsp\symtrack_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L48351) — Создать устройство слежения за символами с параметрами по умолчанию.
- [`audio\dsp\symtrack_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L48352) — Удалить устройство слежения за символами и освободить всю внутреннюю память.
- [`audio\dsp\symtrack_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L48353) — Синхронизировать один входной отсчёт.
- [`audio\dsp\symtrack_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L48354) — Синхронизировать входной массив данных.
- [`audio\dsp\symtrack_rrrf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L48355) — Получить внутреннюю ширину полосы `symtrack`.
- [`audio\dsp\symtrack_rrrf_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L48356) — Получить коэффициент избыточной полосы фильтра `symtrack`.
- [`audio\dsp\symtrack_rrrf_get_ftype`](../../docs/core_catalog/bindings/audio.lm2#L48357) — Получить тип фильтра `symtrack`.
- [`audio\dsp\symtrack_rrrf_get_k`](../../docs/core_catalog/bindings/audio.lm2#L48358) — Получить число отсчётов на символ `symtrack`.
- [`audio\dsp\symtrack_rrrf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L48359) — Получить полудлину фильтра `symtrack` в символах.
- [`audio\dsp\symtrack_rrrf_get_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L48360) — Получить схему модуляции `symtrack`.
- [`audio\dsp\symtrack_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L48361) — Вывести параметры устройства слежения за символами.
- [`audio\dsp\symtrack_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L48362) — Сбросить внутреннее состояние устройства слежения за символами.
- [`audio\dsp\symtrack_rrrf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L48363) — Задать внутреннюю ширину полосы `symtrack`.
- [`audio\dsp\symtrack_rrrf_set_eq_cm`](../../docs/core_catalog/bindings/audio.lm2#L48364) — Выбрать эквализацию `symtrack` по постоянному модулю, используемую по умолчанию.
- [`audio\dsp\symtrack_rrrf_set_eq_dd`](../../docs/core_catalog/bindings/audio.lm2#L48365) — Выбрать эквализацию `symtrack` по принятым решениям.
- [`audio\dsp\symtrack_rrrf_set_eq_off`](../../docs/core_catalog/bindings/audio.lm2#L48366)
- [`audio\dsp\symtrack_rrrf_set_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L48367) — Задать схему модуляции `symtrack`.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
