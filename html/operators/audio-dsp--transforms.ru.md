# Спектральные преобразования

Спектральные преобразования — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

FFT переводит блок между временным и частотным представлениями. Анализаторы спектра накапливают оценки по последовательным блокам; спектрограмма и waterfall дополнительно связывают спектр со временем.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L4636) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-transforms"></a>
## Спектральные преобразования

Преобразование сигналов и оценка их спектральных характеристик.


<a id="family-dsp-asgram"></a>
### Текстовое представление спектра

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_nfft` | Число частотных отсчётов спектра и ширина строки ASCII. |
| `_x`, `_n` | Входные `_x` и выходные `_y` отсчёты; блочные формы обрабатывают `_n` элементов. |
| `_ascii`, `_peakval`, `_peakfreq` | Выходная строка и значения пика: уровень в dB и нормированная частота. |
| `_ref`, `_div` | Опорный уровень и шаг шкалы ASCII в dB. |

- [`audio\dsp\asgramcf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L15509) — Отключить автоматическое масштабирование отображения по оценке уровня шума.
- [`audio\dsp\asgramcf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L15514) — Включить автоматическое масштабирование отображения по оценке уровня шума.
- [`audio\dsp\asgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L15519) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\asgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L20772) — Создать объект `asgram` размера `_nfft`.
- [`audio\dsp\asgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15524) — Удалить `asgram` и освободить всю внутреннюю память.
- [`audio\dsp\asgramcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L8389) — Вычислить периодограмму текущего буфера и вернуть строку ASCII, максимальное значение и его частоту.
- [`audio\dsp\asgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L15529) — Вычислить периодограмму текущего буфера и вывести её в стандартном формате в `stdout`.
- [`audio\dsp\asgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L19823) — Добавить один отсчёт в `asgram`, выполнив внутреннее преобразование при необходимости.
- [`audio\dsp\asgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L15534) — Сбросить внутреннее состояние `asgram`.
- [`audio\dsp\asgramcf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L7715) — Задать десять символов отображения по возрастанию интенсивности.
- [`audio\dsp\asgramcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L6606) — Задать масштаб и смещение спектрограммы в децибелах для отображения.
- [`audio\dsp\asgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L9906) — Записать блок отсчётов в `asgram`, выполняя внутренние преобразования по необходимости.
- [`audio\dsp\asgramf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L15539) — Отключить автоматическое масштабирование отображения по оценке уровня шума.
- [`audio\dsp\asgramf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L15544) — Включить автоматическое масштабирование отображения по оценке уровня шума.
- [`audio\dsp\asgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L15549) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\asgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L20777) — Создать объект `asgram` размера `_nfft`.
- [`audio\dsp\asgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15554) — Удалить `asgram` и освободить всю внутреннюю память.
- [`audio\dsp\asgramf_execute`](../../docs/core_catalog/bindings/audio.lm2#L8394) — Вычислить периодограмму текущего буфера и вернуть строку ASCII, максимальное значение и его частоту.
- [`audio\dsp\asgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L15559) — Вычислить периодограмму текущего буфера и вывести её в стандартном формате в `stdout`.
- [`audio\dsp\asgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L6474) — Добавить один отсчёт в `asgram`, выполнив внутреннее преобразование при необходимости.
- [`audio\dsp\asgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L15564) — Сбросить внутреннее состояние `asgram`.
- [`audio\dsp\asgramf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L7720) — Задать десять символов отображения по возрастанию интенсивности.
- [`audio\dsp\asgramf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L6611) — Задать масштаб и смещение спектрограммы в децибелах для отображения.
- [`audio\dsp\asgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L8913) — Записать блок отсчётов в `asgram`, выполняя внутренние преобразования по необходимости.


<a id="family-dsp-fft"></a>
### Преобразование Fourier

| Аргументы | Назначение и использование |
| --- | --- |
| `_p` | Подготовленный план FFT, сохраняемый между вычислениями. |
| `_n`, `_x`, `_y` | Длина преобразования и входной/выходной массивы соответствующего типа. |
| `_dir`, `_type`, `_flags` | Направление FFT либо тип вещественного преобразования и флаги планирования. |

- [`audio\dsp\fft_create_plan`](../../docs/core_catalog/bindings/audio.lm2#L14179) — Создать обычное одномерное комплексное преобразование.
- [`audio\dsp\fft_create_plan_r2r_1d`](../../docs/core_catalog/bindings/audio.lm2#L14008) — Создать одномерное преобразование вещественных данных в вещественные.
- [`audio\dsp\fft_destroy_plan`](../../docs/core_catalog/bindings/audio.lm2#L15223) — Удалить преобразование и освободить всю внутреннюю память.
- [`audio\dsp\fft_execute`](../../docs/core_catalog/bindings/audio.lm2#L15228) — Преобразовать назначенный входной буфер и записать результат в назначенный выходной буфер.
- [`audio\dsp\fft_free`](../../docs/core_catalog/bindings/audio.lm2#L20219) — Освободить одномерный массив, выделенный `fft_malloc`.
- [`audio\dsp\fft_malloc`](../../docs/core_catalog/bindings/audio.lm2#L20686) — Выделить одномерный массив аналогично `malloc`.
- [`audio\dsp\fft_print_plan`](../../docs/core_catalog/bindings/audio.lm2#L15233) — Вывести план преобразования и внутреннюю стратегию в `stdout`.
- [`audio\dsp\fft_r2r_1d_run`](../../docs/core_catalog/bindings/audio.lm2#L14013) — Выполнить одномерное вещественное FFT на `n` точках, создав план внутри вызова.
- [`audio\dsp\fft_run`](../../docs/core_catalog/bindings/audio.lm2#L14184) — Выполнить FFT на `n` точках, создав план внутри вызова.
- [`audio\dsp\fft_shift`](../../docs/core_catalog/bindings/audio.lm2#L12735) — Выполнить FFT-сдвиг `_n` элементов за время `O(n)` с памятью `O(1)`.
- [`audio\dsp\liquid_fftwf_cleanup_wrapper`](../../docs/core_catalog/bindings/audio.lm2#L14887) — Освободить постоянные данные планировщика FFTW, если используется эта библиотека.


<a id="family-dsp-fftfilt"></a>
### Блочная фильтрация через FFT

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_h`, `_h_len` | Коэффициенты фильтра и число коэффициентов. |
| `_x`, `_y`, `_n` | Блоки входа и выхода по `_n` отсчётов; `_n` выбирается при создании FFT-фильтра. |
| `_scale` | Множитель выходных отсчётов: значение для `set_scale`, место для результата `get_scale`. |

- [`audio\dsp\fftfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L16324) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\fftfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L13132) — Создать FIR-фильтр на основе FFT с внешними коэффициентами.
- [`audio\dsp\fftfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16329) — Удалить фильтр и освободить всю внутреннюю память.
- [`audio\dsp\fftfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9621) — Обработать блок с внутренними буфером и коэффициентами фильтра; `_x` и `_y` могут совпадать.
- [`audio\dsp\fftfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L16334) — Получить длину массива внутренних коэффициентов фильтра.
- [`audio\dsp\fftfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L9054) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\fftfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L16339) — Вывести сведения о фильтре в `stdout`.
- [`audio\dsp\fftfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16344) — Сбросить внутренний буфер фильтра.
- [`audio\dsp\fftfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L19703) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\fftfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L16349) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\fftfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L11857) — Создать FIR-фильтр на основе FFT с внешними коэффициентами.
- [`audio\dsp\fftfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16354) — Удалить фильтр и освободить всю внутреннюю память.
- [`audio\dsp\fftfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9626) — Обработать блок с внутренними буфером и коэффициентами фильтра; `_x` и `_y` могут совпадать.
- [`audio\dsp\fftfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L16359) — Получить длину массива внутренних коэффициентов фильтра.
- [`audio\dsp\fftfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L8008) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\fftfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L16364) — Вывести сведения о фильтре в `stdout`.
- [`audio\dsp\fftfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16369) — Сбросить внутренний буфер фильтра.
- [`audio\dsp\fftfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L6272) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\fftfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L16374) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\fftfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L11862) — Создать FIR-фильтр на основе FFT с внешними коэффициентами.
- [`audio\dsp\fftfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16379) — Удалить фильтр и освободить всю внутреннюю память.
- [`audio\dsp\fftfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L8598) — Обработать блок с внутренними буфером и коэффициентами фильтра; `_x` и `_y` могут совпадать.
- [`audio\dsp\fftfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L16384) — Получить длину массива внутренних коэффициентов фильтра.
- [`audio\dsp\fftfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L8013) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\fftfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L16389) — Вывести сведения о фильтре в `stdout`.
- [`audio\dsp\fftfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16394) — Сбросить внутренний буфер фильтра.
- [`audio\dsp\fftfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L6277) — Задать масштаб выходных данных фильтра.


<a id="family-dsp-spgram"></a>
### Оценка спектра

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_nfft`, `_window_len`, `_delay`, `_wtype` | Размер FFT, длина окна, шаг между спектрами в отсчётах и тип окна. |
| `_x`, `_n` | Входные отсчёты и число отсчётов блока. |
| `_psd` | Массив из `_nfft` значений спектральной плотности; `get_psd` выдаёт dB, `get_psd_mag` — линейные значения. |
| `_alpha` | Коэффициент накопления/сглаживания спектральной оценки. |
| `_freq`, `_rate` | Центральная частота и частота дискретизации для подписей шкалы. |
| `_filename` | Параметры вывода спектрограммы: имя файла, команды оформления, размер изображения и число сохраняемых временных срезов. |

- [`audio\dsp\spgramcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L18914) — Сбросить внутреннее состояние, сохранив внутренний буфер.
- [`audio\dsp\spgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L18919) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\spgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L13849) — Создать периодограмму с полным набором параметров.
- [`audio\dsp\spgramcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L20782) — Создать периодограмму с заданным размером преобразования, окном Kaiser–Bessel длины `_nfft/2` и шагом `_nfft/4`.
- [`audio\dsp\spgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18924) — Удалить периодограмму и освободить всю внутреннюю память.
- [`audio\dsp\spgramcf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L14255) — Оценить спектр входного сигнала с помощью временного объекта.
- [`audio\dsp\spgramcf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L7836) — Выгрузить самостоятельный файл gnuplot со спектром; вернуть `0` при успехе, ненулевое значение при ошибке.
- [`audio\dsp\spgramcf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L18929) — Получить ширину полосы фильтра накопления квадратов модулей независимых преобразований.
- [`audio\dsp\spgramcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L18934) — Получить интервал между преобразованиями.
- [`audio\dsp\spgramcf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L18939) — Получить размер преобразования FFT.
- [`audio\dsp\spgramcf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L18944) — Получить число отсчётов, обработанных после сброса.
- [`audio\dsp\spgramcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L18949) — Получить число отсчётов, обработанных с момента создания объекта.
- [`audio\dsp\spgramcf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L18954) — Получить число преобразований после сброса.
- [`audio\dsp\spgramcf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L18959) — Получить число преобразований с момента создания объекта.
- [`audio\dsp\spgramcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L7971) — Вычислить периодограмму текущего буфера со сдвигом FFT и значениями в децибелах.
- [`audio\dsp\spgramcf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L7976) — Вычислить периодограмму текущего буфера со сдвигом FFT и линейными значениями.
- [`audio\dsp\spgramcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L18964) — Получить длину входного окна сглаживания.
- [`audio\dsp\spgramcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L18969) — Получить тип окна оценки спектра.
- [`audio\dsp\spgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L18974) — Вывести внутреннее состояние объекта в `stdout`.
- [`audio\dsp\spgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L19893) — Добавить один отсчёт в объект, выполнив внутреннее преобразование при необходимости.
- [`audio\dsp\spgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L18979) — Полностью вернуть объект в исходное состояние.
- [`audio\dsp\spgramcf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L5656) — Задать ширину полосы фильтра накопления квадратов модулей независимых преобразований.
- [`audio\dsp\spgramcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L6032) — Задать центральную частоту принятого сигнала.
- [`audio\dsp\spgramcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L6210) — Задать частоту отсчётов принятого сигнала.
- [`audio\dsp\spgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L9976) — Записать блок отсчётов в объект, выполняя внутреннее преобразование по необходимости.
- [`audio\dsp\spgramf_clear`](../../docs/core_catalog/bindings/audio.lm2#L18984) — Сбросить внутреннее состояние, сохранив внутренний буфер.
- [`audio\dsp\spgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L18989) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\spgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L13854) — Создать периодограмму с полным набором параметров.
- [`audio\dsp\spgramf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L20787) — Создать периодограмму с заданным размером преобразования, окном Kaiser–Bessel длины `_nfft/2` и шагом `_nfft/4`.
- [`audio\dsp\spgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18994) — Удалить периодограмму и освободить всю внутреннюю память.
- [`audio\dsp\spgramf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L14079) — Оценить спектр входного сигнала с помощью временного объекта.
- [`audio\dsp\spgramf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L7841) — Выгрузить самостоятельный файл gnuplot со спектром; вернуть `0` при успехе, ненулевое значение при ошибке.
- [`audio\dsp\spgramf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L18999) — Получить ширину полосы фильтра накопления квадратов модулей независимых преобразований.
- [`audio\dsp\spgramf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L19004) — Получить интервал между преобразованиями.
- [`audio\dsp\spgramf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L19009) — Получить размер преобразования FFT.
- [`audio\dsp\spgramf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L19014) — Получить число отсчётов, обработанных после сброса.
- [`audio\dsp\spgramf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L19019) — Получить число отсчётов, обработанных с момента создания объекта.
- [`audio\dsp\spgramf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L19024) — Получить число преобразований после сброса.
- [`audio\dsp\spgramf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L19029) — Получить число преобразований с момента создания объекта.
- [`audio\dsp\spgramf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L7981) — Вычислить периодограмму текущего буфера со сдвигом FFT и значениями в децибелах.
- [`audio\dsp\spgramf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L7986) — Вычислить периодограмму текущего буфера со сдвигом FFT и линейными значениями.
- [`audio\dsp\spgramf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L19034) — Получить длину входного окна сглаживания.
- [`audio\dsp\spgramf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L19039) — Получить тип окна оценки спектра.
- [`audio\dsp\spgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L19044) — Вывести внутреннее состояние объекта в `stdout`.
- [`audio\dsp\spgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L6519) — Добавить один отсчёт в объект, выполнив внутреннее преобразование при необходимости.
- [`audio\dsp\spgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L19049) — Полностью вернуть объект в исходное состояние.
- [`audio\dsp\spgramf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L5661) — Задать ширину полосы фильтра накопления квадратов модулей независимых преобразований.
- [`audio\dsp\spgramf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L6037) — Задать центральную частоту принятого сигнала.
- [`audio\dsp\spgramf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L6215) — Задать частоту отсчётов принятого сигнала.
- [`audio\dsp\spgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L8948) — Записать блок отсчётов в объект, выполняя внутреннее преобразование по необходимости.


<a id="family-dsp-spwaterfall"></a>
### Спектр во времени

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_nfft`, `_window_len`, `_delay`, `_wtype` | Размер FFT, длина окна, шаг между спектрами в отсчётах и тип окна. |
| `_x`, `_n` | Входные отсчёты и число отсчётов блока. |
| `_freq`, `_rate` | Центральная частота и частота дискретизации для подписей шкалы. |
| `_base`, `_commands`, `_width`, `_height`, `_time` | Параметры вывода спектрограммы: имя файла, команды оформления, размер изображения и число сохраняемых временных срезов. |

- [`audio\dsp\spwaterfallcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L19054) — Сбросить внутреннее состояние, сохранив внутренний буфер.
- [`audio\dsp\spwaterfallcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L19059) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\spwaterfallcf_create`](../../docs/core_catalog/bindings/audio.lm2#L13869) — Создать спектральную диаграмму с полным набором параметров.
- [`audio\dsp\spwaterfallcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L20798) — Создать спектральную диаграмму с окном Kaiser–Bessel и параметрами по умолчанию.
- [`audio\dsp\spwaterfallcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L19064) — Удалить спектральную диаграмму и освободить всю внутреннюю память.
- [`audio\dsp\spwaterfallcf_export`](../../docs/core_catalog/bindings/audio.lm2#L7731) — Выгрузить набор файлов для построения графиков.
- [`audio\dsp\spwaterfallcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L19069) — Получить интервал между преобразованиями оценки спектра.
- [`audio\dsp\spwaterfallcf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L19074) — Получить размер FFT — число столбцов спектральной плотности мощности.
- [`audio\dsp\spwaterfallcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L19079) — Получить число отсчётов, обработанных с момента создания объекта.
- [`audio\dsp\spwaterfallcf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L19084) — Получить число накопленных FFT — число строк спектральной плотности мощности.
- [`audio\dsp\spwaterfallcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L19089) — Получить спектральную плотность мощности размера `nfft × time`.
- [`audio\dsp\spwaterfallcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L19094) — Получить длину окна оценки спектра.
- [`audio\dsp\spwaterfallcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L19099) — Получить тип окна оценки спектра.
- [`audio\dsp\spwaterfallcf_print`](../../docs/core_catalog/bindings/audio.lm2#L19104) — Вывести внутреннее состояние объекта в `stdout`.
- [`audio\dsp\spwaterfallcf_push`](../../docs/core_catalog/bindings/audio.lm2#L19898) — Добавить один отсчёт в объект, выполнив внутреннее преобразование при необходимости.
- [`audio\dsp\spwaterfallcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L19109) — Полностью вернуть объект в исходное состояние.
- [`audio\dsp\spwaterfallcf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L7758) — Задать команды, выполняемые непосредственно перед `plot`.
- [`audio\dsp\spwaterfallcf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L10778) — Задать размер области рисования.
- [`audio\dsp\spwaterfallcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L6042) — Задать центральную частоту принятого сигнала.
- [`audio\dsp\spwaterfallcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L6220) — Задать частоту отсчётов принятого сигнала.
- [`audio\dsp\spwaterfallcf_write`](../../docs/core_catalog/bindings/audio.lm2#L9981) — Записать блок отсчётов в объект, выполняя внутреннее преобразование по необходимости.
- [`audio\dsp\spwaterfallf_clear`](../../docs/core_catalog/bindings/audio.lm2#L19114) — Сбросить внутреннее состояние, сохранив внутренний буфер.
- [`audio\dsp\spwaterfallf_copy`](../../docs/core_catalog/bindings/audio.lm2#L19119) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\spwaterfallf_create`](../../docs/core_catalog/bindings/audio.lm2#L13874) — Создать спектральную диаграмму с полным набором параметров.
- [`audio\dsp\spwaterfallf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L20803) — Создать спектральную диаграмму с окном Kaiser–Bessel и параметрами по умолчанию.
- [`audio\dsp\spwaterfallf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L19124) — Удалить спектральную диаграмму и освободить всю внутреннюю память.
- [`audio\dsp\spwaterfallf_export`](../../docs/core_catalog/bindings/audio.lm2#L7736) — Выгрузить набор файлов для построения графиков.
- [`audio\dsp\spwaterfallf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L19129) — Получить интервал между преобразованиями оценки спектра.
- [`audio\dsp\spwaterfallf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L19134) — Получить размер FFT — число столбцов спектральной плотности мощности.
- [`audio\dsp\spwaterfallf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L19139) — Получить число отсчётов, обработанных с момента создания объекта.
- [`audio\dsp\spwaterfallf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L19144) — Получить число накопленных FFT — число строк спектральной плотности мощности.
- [`audio\dsp\spwaterfallf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L19149) — Получить спектральную плотность мощности размера `nfft × time`.
- [`audio\dsp\spwaterfallf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L19154) — Получить длину окна оценки спектра.
- [`audio\dsp\spwaterfallf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L19159) — Получить тип окна оценки спектра.
- [`audio\dsp\spwaterfallf_print`](../../docs/core_catalog/bindings/audio.lm2#L19164) — Вывести внутреннее состояние объекта в `stdout`.
- [`audio\dsp\spwaterfallf_push`](../../docs/core_catalog/bindings/audio.lm2#L6524) — Добавить один отсчёт в объект, выполнив внутреннее преобразование при необходимости.
- [`audio\dsp\spwaterfallf_reset`](../../docs/core_catalog/bindings/audio.lm2#L19169) — Полностью вернуть объект в исходное состояние.
- [`audio\dsp\spwaterfallf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L7763) — Задать команды, выполняемые непосредственно перед `plot`.
- [`audio\dsp\spwaterfallf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L10783) — Задать размер области рисования.
- [`audio\dsp\spwaterfallf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L6047) — Задать центральную частоту принятого сигнала.
- [`audio\dsp\spwaterfallf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L6225) — Задать частоту отсчётов принятого сигнала.
- [`audio\dsp\spwaterfallf_write`](../../docs/core_catalog/bindings/audio.lm2#L8953) — Записать блок отсчётов в объект, выполняя внутреннее преобразование по необходимости.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
