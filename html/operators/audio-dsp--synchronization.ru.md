# Синхронизация и оценка канала

Синхронизация и оценка канала — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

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

- `audio\dsp\bpresync_cccf_create` — Создать синхронизатор перед демодуляцией по внешней последовательности.
- `audio\dsp\bpresync_cccf_destroy` — Удалить синхронизатор перед демодуляцией и освободить всю внутреннюю память.
- `audio\dsp\bpresync_cccf_execute` — Вычислить корреляцию исходной последовательности с внутренним входным буфером.
- `audio\dsp\bpresync_cccf_print` — Вывести внутреннее состояние синхронизатора перед демодуляцией.
- `audio\dsp\bpresync_cccf_push` — Добавить отсчёт в синхронизатор перед демодуляцией.
- `audio\dsp\bpresync_cccf_reset` — Сбросить внутреннее состояние синхронизатора перед демодуляцией.
- `audio\dsp\bsync_cccf_correlate` — Вычислить корреляцию входного сигнала с внутренней последовательностью.
- `audio\dsp\bsync_cccf_create` — Создать `bsync` по заданной корреляционной последовательности.
- `audio\dsp\bsync_cccf_create_msequence` — Создать двоичный синхронизатор по m-последовательности.
- `audio\dsp\bsync_cccf_destroy` — Удалить двоичный синхронизатор и освободить всю внутреннюю память.
- `audio\dsp\bsync_cccf_print` — Вывести внутренние данные объекта в `stdout`.
- `audio\dsp\bsync_crcf_correlate` — Вычислить корреляцию входного сигнала с внутренней последовательностью.
- `audio\dsp\bsync_crcf_create` — Создать `bsync` по заданной корреляционной последовательности.
- `audio\dsp\bsync_crcf_create_msequence` — Создать двоичный синхронизатор по m-последовательности.
- `audio\dsp\bsync_crcf_destroy` — Удалить двоичный синхронизатор и освободить всю внутреннюю память.
- `audio\dsp\bsync_crcf_print` — Вывести внутренние данные объекта в `stdout`.
- `audio\dsp\bsync_rrrf_correlate` — Вычислить корреляцию входного сигнала с внутренней последовательностью.
- `audio\dsp\bsync_rrrf_create` — Создать `bsync` по заданной корреляционной последовательности.
- `audio\dsp\bsync_rrrf_create_msequence` — Создать двоичный синхронизатор по m-последовательности.
- `audio\dsp\bsync_rrrf_destroy` — Удалить двоичный синхронизатор и освободить всю внутреннюю память.
- `audio\dsp\bsync_rrrf_print` — Вывести внутренние данные объекта в `stdout`.
- `audio\dsp\detector_cccf_correlate` — Пропустить отсчёт через коррелятор детектора перед демодуляцией.
- `audio\dsp\detector_cccf_create`
- `audio\dsp\detector_cccf_destroy` — Удалить детектор перед демодуляцией.
- `audio\dsp\detector_cccf_print` — Вывести внутреннее состояние детектора перед демодуляцией.
- `audio\dsp\detector_cccf_reset` — Сбросить внутреннее состояние детектора перед демодуляцией.
- `audio\dsp\presync_cccf_create` — Создать синхронизатор перед демодуляцией по внешней последовательности.
- `audio\dsp\presync_cccf_destroy` — Удалить синхронизатор перед демодуляцией и освободить всю внутреннюю память.
- `audio\dsp\presync_cccf_execute` — Вычислить корреляцию исходной последовательности с внутренним входным буфером.
- `audio\dsp\presync_cccf_print` — Вывести внутреннее состояние синхронизатора перед демодуляцией.
- `audio\dsp\presync_cccf_push` — Добавить отсчёт в синхронизатор перед демодуляцией.
- `audio\dsp\presync_cccf_reset` — Сбросить внутреннее состояние синхронизатора перед демодуляцией.
- `audio\dsp\qdetector_cccf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\qdetector_cccf_create` — Создать детектор с произвольной последовательностью.
- `audio\dsp\qdetector_cccf_create_linear` — Создать детектор по последовательности символов с внутренним линейным интерполятором.
- `audio\dsp\qdetector_cccf_destroy` — Удалить синхронизатор и освободить всю внутреннюю память.
- `audio\dsp\qdetector_cccf_execute` — Найти последовательность детектором и вернуть указатель на выровненные буферизованные отсчёты.
- `audio\dsp\qdetector_cccf_get_buf_len` — Получить длину выходного буфера после обнаружения.
- `audio\dsp\qdetector_cccf_get_dphi` — Получить оценку смещения частоты несущей обнаруженного кадра.
- `audio\dsp\qdetector_cccf_get_gamma` — Получить усиление канала обнаруженного кадра.
- `audio\dsp\qdetector_cccf_get_phi` — Получить оценку смещения фазы несущей обнаруженного кадра.
- `audio\dsp\qdetector_cccf_get_range` — Получить диапазон поиска смещения несущей.
- `audio\dsp\qdetector_cccf_get_rxy` — Получить выход коррелятора обнаруженного кадра.
- `audio\dsp\qdetector_cccf_get_seq_len` — Получить длину исходной последовательности.
- `audio\dsp\qdetector_cccf_get_sequence` — Получить указатель на исходную последовательность.
- `audio\dsp\qdetector_cccf_get_tau` — Получить оценку дробного временного смещения обнаруженного кадра.
- `audio\dsp\qdetector_cccf_get_threshold`
- `audio\dsp\qdetector_cccf_print` — Вывести сведения о синхронизаторе в `stdout`.
- `audio\dsp\qdetector_cccf_reset` — Сбросить внутренний буфер синхронизатора.
- `audio\dsp\qdetector_cccf_set_range` — Задать диапазон поиска смещения несущей; его увеличение требует больше вычислений в `execute()`.
- `audio\dsp\qdetector_cccf_set_range_index` — Задать диапазон поиска смещения несущей по индексу смещения FFT.
- `audio\dsp\qdetector_cccf_set_threshold` — Задать порог обнаружения от `0` до `1`; подходящее начальное значение — `0.5`.
- `audio\dsp\qdsync_cccf_copy` — Рекурсивно скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\qdsync_cccf_create_linear` — Создать детектор с произвольной последовательностью.
- `audio\dsp\qdsync_cccf_destroy` — Удалить синхронизатор и освободить всю внутреннюю память.
- `audio\dsp\qdsync_cccf_execute` — Обработать блок отсчётов.
- `audio\dsp\qdsync_cccf_get_dphi` — Получить оценку смещения частоты синхронизатора после обнаружения кадра.
- `audio\dsp\qdsync_cccf_get_gamma` — Получить усиление канала синхронизатора после обнаружения кадра.
- `audio\dsp\qdsync_cccf_get_phi` — Получить оценку фазового смещения синхронизатора после обнаружения кадра.
- `audio\dsp\qdsync_cccf_get_range` — Получить диапазон поиска смещения несущей.
- `audio\dsp\qdsync_cccf_get_rxy` — Получить выход коррелятора синхронизатора после обнаружения кадра.
- `audio\dsp\qdsync_cccf_get_seq_len` — Получить длину исходной последовательности.
- `audio\dsp\qdsync_cccf_get_sequence` — Получить указатель на исходную последовательность.
- `audio\dsp\qdsync_cccf_get_tau` — Получить дробное временное смещение синхронизатора после обнаружения кадра.
- `audio\dsp\qdsync_cccf_get_threshold`
- `audio\dsp\qdsync_cccf_is_detected`
- `audio\dsp\qdsync_cccf_is_open`
- `audio\dsp\qdsync_cccf_print` — Вывести сведения о синхронизаторе в `stdout`.
- `audio\dsp\qdsync_cccf_reset` — Сбросить внутренний буфер синхронизатора.
- `audio\dsp\qdsync_cccf_set_buf_len` — Задать размер буфера callback — число символов, передаваемых при каждом вызове.
- `audio\dsp\qdsync_cccf_set_callback` — Задать пользовательский callback.
- `audio\dsp\qdsync_cccf_set_context` — Задать пользовательское значение контекста.
- `audio\dsp\qdsync_cccf_set_range` — Задать диапазон поиска смещения несущей.
- `audio\dsp\qdsync_cccf_set_threshold`


<a id="family-dsp-channel"></a>
### Модель канала

- `audio\dsp\channel_cccf_add_carrier_offset` — Добавить смещение несущей канала.
- `audio\dsp\channel_cccf_add_multipath` — Добавить многолучевые искажения канала.
- `audio\dsp\channel_cccf_add_shadowing` — Добавить медленно меняющееся затенение канала.
- `audio\dsp\channel_cccf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\channel_cccf_create` — Создать модель канала с параметрами по умолчанию.
- `audio\dsp\channel_cccf_destroy` — Удалить модель канала и освободить всю внутреннюю память.
- `audio\dsp\channel_cccf_execute` — Применить искажения канала к одному входному отсчёту.
- `audio\dsp\channel_cccf_execute_block` — Применить искажения канала к блоку отсчётов.
- `audio\dsp\channel_cccf_print` — Вывести внутренние данные модели канала в стандартный вывод.
- `audio\dsp\tvmpch_cccf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\tvmpch_cccf_create` — Создать изменяющуюся во времени модель многолучевого канала с заданными числом коэффициентов, их стандартным отклонением и временем когерентности.
- `audio\dsp\tvmpch_cccf_destroy` — Удалить модель канала и освободить всю внутреннюю память.
- `audio\dsp\tvmpch_cccf_execute`
- `audio\dsp\tvmpch_cccf_execute_block` — Применить искажения канала к блоку отсчётов.
- `audio\dsp\tvmpch_cccf_execute_one` — Обработать один отсчёт фильтром; эквивалентно `push()` и `execute()`.
- `audio\dsp\tvmpch_cccf_print` — Вывести внутренние данные модели канала в стандартный вывод.
- `audio\dsp\tvmpch_cccf_push` — Добавить отсчёт в эмулятор.
- `audio\dsp\tvmpch_cccf_reset` — Сбросить состояние канала и очистить внутренние буферы.


<a id="family-dsp-equalizer"></a>
### Адаптивные эквалайзеры

- `audio\dsp\eqlms_cccf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\eqlms_cccf_copy_coefficients` — Скопировать внутренние коэффициенты во внешний буфер.
- `audio\dsp\eqlms_cccf_create` — Создать LMS-эквалайзер с внешними начальными коэффициентами.
- `audio\dsp\eqlms_cccf_create_lowpass` — Создать LMS-эквалайзер, инициализированный фильтром нижних частот.
- `audio\dsp\eqlms_cccf_create_rnyquist` — Создать LMS-эквалайзер с начальными коэффициентами корневого фильтра Nyquist.
- `audio\dsp\eqlms_cccf_destroy` — Удалить эквалайзер и освободить всю внутреннюю память.
- `audio\dsp\eqlms_cccf_execute` — Вычислить и вернуть внутреннее скалярное произведение.
- `audio\dsp\eqlms_cccf_execute_block` — Обработать блок алгоритмом постоянного модуля с децимацией по `_k` отсчётов.
- `audio\dsp\eqlms_cccf_get_bw` — Получить скорость обучения эквалайзера.
- `audio\dsp\eqlms_cccf_get_coefficients` — Получить указатель на массив коэффициентов.
- `audio\dsp\eqlms_cccf_get_length` — Получить длину эквалайзера — число внутренних коэффициентов.
- `audio\dsp\eqlms_cccf_get_weights` — Получить внутренние коэффициенты эквалайзера.
- `audio\dsp\eqlms_cccf_print` — Вывести внутреннее состояние эквалайзера.
- `audio\dsp\eqlms_cccf_push` — Добавить отсчёт во внутренний буфер эквалайзера.
- `audio\dsp\eqlms_cccf_push_block` — Добавить блок отсчётов во внутренний буфер эквалайзера.
- `audio\dsp\eqlms_cccf_recreate` — Пересоздать LMS-эквалайзер с внешними начальными коэффициентами.
- `audio\dsp\eqlms_cccf_reset` — Сбросить эквалайзер и очистить внутреннее состояние.
- `audio\dsp\eqlms_cccf_set_bw` — Задать скорость обучения эквалайзера.
- `audio\dsp\eqlms_cccf_step` — Выполнить один цикл обучения эквалайзера.
- `audio\dsp\eqlms_cccf_step_blind` — Выполнить один цикл слепого обучения эквалайзера.
- `audio\dsp\eqlms_cccf_train` — Обучить эквалайзер на группе отсчётов.
- `audio\dsp\eqlms_rrrf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\eqlms_rrrf_copy_coefficients` — Скопировать внутренние коэффициенты во внешний буфер.
- `audio\dsp\eqlms_rrrf_create` — Создать LMS-эквалайзер с внешними начальными коэффициентами.
- `audio\dsp\eqlms_rrrf_create_lowpass` — Создать LMS-эквалайзер, инициализированный фильтром нижних частот.
- `audio\dsp\eqlms_rrrf_create_rnyquist` — Создать LMS-эквалайзер с начальными коэффициентами корневого фильтра Nyquist.
- `audio\dsp\eqlms_rrrf_destroy` — Удалить эквалайзер и освободить всю внутреннюю память.
- `audio\dsp\eqlms_rrrf_execute` — Вычислить и вернуть внутреннее скалярное произведение.
- `audio\dsp\eqlms_rrrf_execute_block` — Обработать блок алгоритмом постоянного модуля с децимацией по `_k` отсчётов.
- `audio\dsp\eqlms_rrrf_get_bw` — Получить скорость обучения эквалайзера.
- `audio\dsp\eqlms_rrrf_get_coefficients` — Получить указатель на массив коэффициентов.
- `audio\dsp\eqlms_rrrf_get_length` — Получить длину эквалайзера — число внутренних коэффициентов.
- `audio\dsp\eqlms_rrrf_get_weights` — Получить внутренние коэффициенты эквалайзера.
- `audio\dsp\eqlms_rrrf_print` — Вывести внутреннее состояние эквалайзера.
- `audio\dsp\eqlms_rrrf_push` — Добавить отсчёт во внутренний буфер эквалайзера.
- `audio\dsp\eqlms_rrrf_push_block` — Добавить блок отсчётов во внутренний буфер эквалайзера.
- `audio\dsp\eqlms_rrrf_recreate` — Пересоздать LMS-эквалайзер с внешними начальными коэффициентами.
- `audio\dsp\eqlms_rrrf_reset` — Сбросить эквалайзер и очистить внутреннее состояние.
- `audio\dsp\eqlms_rrrf_set_bw` — Задать скорость обучения эквалайзера.
- `audio\dsp\eqlms_rrrf_step` — Выполнить один цикл обучения эквалайзера.
- `audio\dsp\eqlms_rrrf_step_blind` — Выполнить один цикл слепого обучения эквалайзера.
- `audio\dsp\eqlms_rrrf_train` — Обучить эквалайзер на группе отсчётов.
- `audio\dsp\eqrls_cccf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\eqrls_cccf_create` — Создать RLS-эквалайзер с внешними начальными коэффициентами.
- `audio\dsp\eqrls_cccf_destroy` — Удалить эквалайзер и освободить всю внутреннюю память.
- `audio\dsp\eqrls_cccf_execute` — Вычислить и вернуть внутреннее скалярное произведение.
- `audio\dsp\eqrls_cccf_get_bw` — Получить скорость обучения эквалайзера.
- `audio\dsp\eqrls_cccf_get_weights` — Получить внутренние коэффициенты эквалайзера.
- `audio\dsp\eqrls_cccf_print` — Вывести внутреннее состояние эквалайзера.
- `audio\dsp\eqrls_cccf_push` — Добавить отсчёт во внутренний буфер эквалайзера.
- `audio\dsp\eqrls_cccf_recreate` — Пересоздать эквалайзер с внешними начальными коэффициентами.
- `audio\dsp\eqrls_cccf_reset` — Сбросить эквалайзер и очистить внутреннее состояние.
- `audio\dsp\eqrls_cccf_set_bw` — Задать скорость обучения эквалайзера.
- `audio\dsp\eqrls_cccf_step` — Выполнить один цикл обучения эквалайзера.
- `audio\dsp\eqrls_cccf_train` — Обучить эквалайзер на группе отсчётов.
- `audio\dsp\eqrls_rrrf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\eqrls_rrrf_create` — Создать RLS-эквалайзер с внешними начальными коэффициентами.
- `audio\dsp\eqrls_rrrf_destroy` — Удалить эквалайзер и освободить всю внутреннюю память.
- `audio\dsp\eqrls_rrrf_execute` — Вычислить и вернуть внутреннее скалярное произведение.
- `audio\dsp\eqrls_rrrf_get_bw` — Получить скорость обучения эквалайзера.
- `audio\dsp\eqrls_rrrf_get_weights` — Получить внутренние коэффициенты эквалайзера.
- `audio\dsp\eqrls_rrrf_print` — Вывести внутреннее состояние эквалайзера.
- `audio\dsp\eqrls_rrrf_push` — Добавить отсчёт во внутренний буфер эквалайзера.
- `audio\dsp\eqrls_rrrf_recreate` — Пересоздать эквалайзер с внешними начальными коэффициентами.
- `audio\dsp\eqrls_rrrf_reset` — Сбросить эквалайзер и очистить внутреннее состояние.
- `audio\dsp\eqrls_rrrf_set_bw` — Задать скорость обучения эквалайзера.
- `audio\dsp\eqrls_rrrf_step` — Выполнить один цикл обучения эквалайзера.
- `audio\dsp\eqrls_rrrf_train` — Обучить эквалайзер на группе отсчётов.


<a id="family-dsp-pilot"></a>
### Пилотные символы

- `audio\dsp\qpilot_num_pilots` — Получить число пилотных символов кадра.
- `audio\dsp\qpilotgen_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\qpilotgen_create` — Создать кодировщик пакетов.
- `audio\dsp\qpilotgen_destroy` — Удалить объект и освободить всю внутреннюю память.
- `audio\dsp\qpilotgen_execute` — Вставить пилотные символы во входную последовательность.
- `audio\dsp\qpilotgen_print` — Вывести сведения о генераторе пакетов в `stdout`.
- `audio\dsp\qpilotgen_recreate` — Пересоздать кодировщик пакетов.
- `audio\dsp\qpilotgen_reset` — Вернуть генератор пакетов в исходное состояние.
- `audio\dsp\qpilotsync_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\qpilotsync_create`
- `audio\dsp\qpilotsync_destroy` — Удалить объект и освободить всю внутреннюю память.
- `audio\dsp\qpilotsync_execute` — Восстановить символы принятого кадра.
- `audio\dsp\qpilotsync_get_dphi` — Получить оценку смещения частоты несущей в радианах на отсчёт.
- `audio\dsp\qpilotsync_get_evm` — Получить оценку модуля вектора ошибки в децибелах.
- `audio\dsp\qpilotsync_get_gain` — Получить линейную оценку усиления сигнала.
- `audio\dsp\qpilotsync_get_phi` — Получить оценку смещения фазы несущей в радианах.
- `audio\dsp\qpilotsync_print` — Вывести сведения о генераторе пакетов в `stdout`.
- `audio\dsp\qpilotsync_recreate`
- `audio\dsp\qpilotsync_reset` — Вернуть синхронизатор пакетов в исходное состояние.


<a id="family-dsp-symsync"></a>
### Время символов

- `audio\dsp\symsync_crcf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\symsync_crcf_create` — Создать синхронизатор с внешними коэффициентами.
- `audio\dsp\symsync_crcf_create_kaiser` — Создать символьный синхронизатор на интерполирующем фильтре Kaiser.
- `audio\dsp\symsync_crcf_create_rnyquist` — Создать символьный синхронизатор по корневому прототипу Nyquist.
- `audio\dsp\symsync_crcf_destroy` — Удалить символьный синхронизатор и освободить всю внутреннюю память.
- `audio\dsp\symsync_crcf_execute` — Синхронизировать входной массив данных.
- `audio\dsp\symsync_crcf_get_del` — Получить внутренний размер шага синхронизатора.
- `audio\dsp\symsync_crcf_get_rate` — Получить внутреннее отношение частот ресемплинга синхронизатора.
- `audio\dsp\symsync_crcf_get_tau`
- `audio\dsp\symsync_crcf_is_locked` — Получить состояние фиксации петли символьной синхронизации: `1` — зафиксирована, `0` — свободна.
- `audio\dsp\symsync_crcf_lock` — Зафиксировать петлю управления символьного синхронизатора.
- `audio\dsp\symsync_crcf_print` — Вывести параметры символьного синхронизатора в `stdout`.
- `audio\dsp\symsync_crcf_reset` — Сбросить внутреннее состояние символьного синхронизатора.
- `audio\dsp\symsync_crcf_set_del` — Задать внутренний размер шага синхронизатора.
- `audio\dsp\symsync_crcf_set_lf_bw`
- `audio\dsp\symsync_crcf_set_output_rate` — Задать число выходных отсчётов синхронизатора на символ.
- `audio\dsp\symsync_crcf_set_rate` — Задать внутреннее отношение частот ресемплинга синхронизатора.
- `audio\dsp\symsync_crcf_unlock` — Снять фиксацию петли управления символьного синхронизатора.
- `audio\dsp\symsync_rrrf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\symsync_rrrf_create` — Создать синхронизатор с внешними коэффициентами.
- `audio\dsp\symsync_rrrf_create_kaiser` — Создать символьный синхронизатор на интерполирующем фильтре Kaiser.
- `audio\dsp\symsync_rrrf_create_rnyquist` — Создать символьный синхронизатор по корневому прототипу Nyquist.
- `audio\dsp\symsync_rrrf_destroy` — Удалить символьный синхронизатор и освободить всю внутреннюю память.
- `audio\dsp\symsync_rrrf_execute` — Синхронизировать входной массив данных.
- `audio\dsp\symsync_rrrf_get_del` — Получить внутренний размер шага синхронизатора.
- `audio\dsp\symsync_rrrf_get_rate` — Получить внутреннее отношение частот ресемплинга синхронизатора.
- `audio\dsp\symsync_rrrf_get_tau`
- `audio\dsp\symsync_rrrf_is_locked` — Получить состояние фиксации петли символьной синхронизации: `1` — зафиксирована, `0` — свободна.
- `audio\dsp\symsync_rrrf_lock` — Зафиксировать петлю управления символьного синхронизатора.
- `audio\dsp\symsync_rrrf_print` — Вывести параметры символьного синхронизатора в `stdout`.
- `audio\dsp\symsync_rrrf_reset` — Сбросить внутреннее состояние символьного синхронизатора.
- `audio\dsp\symsync_rrrf_set_del` — Задать внутренний размер шага синхронизатора.
- `audio\dsp\symsync_rrrf_set_lf_bw`
- `audio\dsp\symsync_rrrf_set_output_rate` — Задать число выходных отсчётов синхронизатора на символ.
- `audio\dsp\symsync_rrrf_set_rate` — Задать внутреннее отношение частот ресемплинга синхронизатора.
- `audio\dsp\symsync_rrrf_unlock` — Снять фиксацию петли управления символьного синхронизатора.


<a id="family-dsp-symtrack"></a>
### Отслеживание символов

- `audio\dsp\symtrack_cccf_adjust_frequency` — Скорректировать частоту внутреннего NCO.
- `audio\dsp\symtrack_cccf_adjust_phase` — Скорректировать фазу внутреннего NCO.
- `audio\dsp\symtrack_cccf_create` — Создать устройство слежения за символами с заданными параметрами.
- `audio\dsp\symtrack_cccf_create_default` — Создать устройство слежения за символами с параметрами по умолчанию.
- `audio\dsp\symtrack_cccf_destroy` — Удалить устройство слежения за символами и освободить всю внутреннюю память.
- `audio\dsp\symtrack_cccf_execute` — Синхронизировать один входной отсчёт.
- `audio\dsp\symtrack_cccf_execute_block` — Синхронизировать входной массив данных.
- `audio\dsp\symtrack_cccf_get_bandwidth` — Получить внутреннюю ширину полосы `symtrack`.
- `audio\dsp\symtrack_cccf_get_beta` — Получить коэффициент избыточной полосы фильтра `symtrack`.
- `audio\dsp\symtrack_cccf_get_ftype` — Получить тип фильтра `symtrack`.
- `audio\dsp\symtrack_cccf_get_k` — Получить число отсчётов на символ `symtrack`.
- `audio\dsp\symtrack_cccf_get_m` — Получить полудлину фильтра `symtrack` в символах.
- `audio\dsp\symtrack_cccf_get_modscheme` — Получить схему модуляции `symtrack`.
- `audio\dsp\symtrack_cccf_print` — Вывести параметры устройства слежения за символами.
- `audio\dsp\symtrack_cccf_reset` — Сбросить внутреннее состояние устройства слежения за символами.
- `audio\dsp\symtrack_cccf_set_bandwidth` — Задать внутреннюю ширину полосы `symtrack`.
- `audio\dsp\symtrack_cccf_set_eq_cm` — Выбрать эквализацию `symtrack` по постоянному модулю, используемую по умолчанию.
- `audio\dsp\symtrack_cccf_set_eq_dd` — Выбрать эквализацию `symtrack` по принятым решениям.
- `audio\dsp\symtrack_cccf_set_eq_off`
- `audio\dsp\symtrack_cccf_set_modscheme` — Задать схему модуляции `symtrack`.
- `audio\dsp\symtrack_rrrf_adjust_frequency` — Скорректировать частоту внутреннего NCO.
- `audio\dsp\symtrack_rrrf_adjust_phase` — Скорректировать фазу внутреннего NCO.
- `audio\dsp\symtrack_rrrf_create` — Создать устройство слежения за символами с заданными параметрами.
- `audio\dsp\symtrack_rrrf_create_default` — Создать устройство слежения за символами с параметрами по умолчанию.
- `audio\dsp\symtrack_rrrf_destroy` — Удалить устройство слежения за символами и освободить всю внутреннюю память.
- `audio\dsp\symtrack_rrrf_execute` — Синхронизировать один входной отсчёт.
- `audio\dsp\symtrack_rrrf_execute_block` — Синхронизировать входной массив данных.
- `audio\dsp\symtrack_rrrf_get_bandwidth` — Получить внутреннюю ширину полосы `symtrack`.
- `audio\dsp\symtrack_rrrf_get_beta` — Получить коэффициент избыточной полосы фильтра `symtrack`.
- `audio\dsp\symtrack_rrrf_get_ftype` — Получить тип фильтра `symtrack`.
- `audio\dsp\symtrack_rrrf_get_k` — Получить число отсчётов на символ `symtrack`.
- `audio\dsp\symtrack_rrrf_get_m` — Получить полудлину фильтра `symtrack` в символах.
- `audio\dsp\symtrack_rrrf_get_modscheme` — Получить схему модуляции `symtrack`.
- `audio\dsp\symtrack_rrrf_print` — Вывести параметры устройства слежения за символами.
- `audio\dsp\symtrack_rrrf_reset` — Сбросить внутреннее состояние устройства слежения за символами.
- `audio\dsp\symtrack_rrrf_set_bandwidth` — Задать внутреннюю ширину полосы `symtrack`.
- `audio\dsp\symtrack_rrrf_set_eq_cm` — Выбрать эквализацию `symtrack` по постоянному модулю, используемую по умолчанию.
- `audio\dsp\symtrack_rrrf_set_eq_dd` — Выбрать эквализацию `symtrack` по принятым решениям.
- `audio\dsp\symtrack_rrrf_set_eq_off`
- `audio\dsp\symtrack_rrrf_set_modscheme` — Задать схему модуляции `symtrack`.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
