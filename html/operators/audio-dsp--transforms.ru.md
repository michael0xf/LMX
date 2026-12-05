# Спектральные преобразования

Спектральные преобразования — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

FFT переводит блок между временным и частотным представлениями. Анализаторы спектра накапливают оценки по последовательным блокам; спектрограмма и waterfall дополнительно связывают спектр со временем.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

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

- [`audio\dsp\asgramcf_autoscale_disable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22373) — Отключить автоматическое масштабирование отображения по оценке уровня шума.
- [`audio\dsp\asgramcf_autoscale_enable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22385) — Включить автоматическое масштабирование отображения по оценке уровня шума.
- [`audio\dsp\asgramcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22397) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\asgramcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22409) — Создать объект `asgram` размера `_nfft`.
- [`audio\dsp\asgramcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22421) — Удалить `asgram` и освободить всю внутреннюю память.
- [`audio\dsp\asgramcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22433) — Вычислить периодограмму текущего буфера и вернуть строку ASCII, максимальное значение и его частоту.
- [`audio\dsp\asgramcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22448) — Вычислить периодограмму текущего буфера и вывести её в стандартном формате в `stdout`.
- [`audio\dsp\asgramcf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22460) — Добавить один отсчёт в `asgram`, выполнив внутреннее преобразование при необходимости.
- [`audio\dsp\asgramcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22473) — Сбросить внутреннее состояние `asgram`.
- [`audio\dsp\asgramcf_set_display`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22485) — Задать десять символов отображения по возрастанию интенсивности.
- [`audio\dsp\asgramcf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22498) — Задать масштаб и смещение спектрограммы в децибелах для отображения.
- [`audio\dsp\asgramcf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22512) — Записать блок отсчётов в `asgram`, выполняя внутренние преобразования по необходимости.
- [`audio\dsp\asgramf_autoscale_disable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22526) — Отключить автоматическое масштабирование отображения по оценке уровня шума.
- [`audio\dsp\asgramf_autoscale_enable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22538) — Включить автоматическое масштабирование отображения по оценке уровня шума.
- [`audio\dsp\asgramf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22550) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\asgramf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22562) — Создать объект `asgram` размера `_nfft`.
- [`audio\dsp\asgramf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22574) — Удалить `asgram` и освободить всю внутреннюю память.
- [`audio\dsp\asgramf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22586) — Вычислить периодограмму текущего буфера и вернуть строку ASCII, максимальное значение и его частоту.
- [`audio\dsp\asgramf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22601) — Вычислить периодограмму текущего буфера и вывести её в стандартном формате в `stdout`.
- [`audio\dsp\asgramf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22613) — Добавить один отсчёт в `asgram`, выполнив внутреннее преобразование при необходимости.
- [`audio\dsp\asgramf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22626) — Сбросить внутреннее состояние `asgram`.
- [`audio\dsp\asgramf_set_display`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22638) — Задать десять символов отображения по возрастанию интенсивности.
- [`audio\dsp\asgramf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22651) — Задать масштаб и смещение спектрограммы в децибелах для отображения.
- [`audio\dsp\asgramf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22665) — Записать блок отсчётов в `asgram`, выполняя внутренние преобразования по необходимости.


<a id="family-dsp-fft"></a>
### Преобразование Fourier

| Аргументы | Назначение и использование |
| --- | --- |
| `_p` | Подготовленный план FFT, сохраняемый между вычислениями. |
| `_n`, `_x`, `_y` | Длина преобразования и входной/выходной массивы соответствующего типа. |
| `_dir`, `_type`, `_flags` | Направление FFT либо тип вещественного преобразования и флаги планирования. |

- [`audio\dsp\fft_create_plan`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27860) — Создать обычное одномерное комплексное преобразование.
- [`audio\dsp\fft_create_plan_r2r_1d`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27876) — Создать одномерное преобразование вещественных данных в вещественные.
- [`audio\dsp\fft_destroy_plan`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27892) — Удалить преобразование и освободить всю внутреннюю память.
- [`audio\dsp\fft_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27904) — Преобразовать назначенный входной буфер и записать результат в назначенный выходной буфер.
- [`audio\dsp\fft_free`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27916) — Освободить одномерный массив, выделенный `fft_malloc`.
- [`audio\dsp\fft_malloc`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27928) — Выделить одномерный массив аналогично `malloc`.
- [`audio\dsp\fft_print_plan`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27940) — Вывести план преобразования и внутреннюю стратегию в `stdout`.
- [`audio\dsp\fft_r2r_1d_run`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27952) — Выполнить одномерное вещественное FFT на `n` точках, создав план внутри вызова.
- [`audio\dsp\fft_run`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27968) — Выполнить FFT на `n` точках, создав план внутри вызова.
- [`audio\dsp\fft_shift`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27984) — Выполнить FFT-сдвиг `_n` элементов за время `O(n)` с памятью `O(1)`.
- [`audio\dsp\liquid_fftwf_cleanup_wrapper`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37079) — Освободить постоянные данные планировщика FFTW, если используется эта библиотека.


<a id="family-dsp-fftfilt"></a>
### Блочная фильтрация через FFT

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_h`, `_h_len` | Коэффициенты фильтра и число коэффициентов. |
| `_x`, `_y`, `_n` | Блоки входа и выхода по `_n` отсчётов; `_n` выбирается при создании FFT-фильтра. |
| `_scale` | Множитель выходных отсчётов: значение для `set_scale`, место для результата `get_scale`. |

- [`audio\dsp\fftfilt_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27997) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\fftfilt_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28009) — Создать FIR-фильтр на основе FFT с внешними коэффициентами.
- [`audio\dsp\fftfilt_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28023) — Удалить фильтр и освободить всю внутреннюю память.
- [`audio\dsp\fftfilt_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28035) — Обработать блок с внутренними буфером и коэффициентами фильтра; `_x` и `_y` могут совпадать.
- [`audio\dsp\fftfilt_cccf_get_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28049) — Получить длину массива внутренних коэффициентов фильтра.
- [`audio\dsp\fftfilt_cccf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28061) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\fftfilt_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28074) — Вывести сведения о фильтре в `stdout`.
- [`audio\dsp\fftfilt_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28086) — Сбросить внутренний буфер фильтра.
- [`audio\dsp\fftfilt_cccf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28098) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\fftfilt_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28111) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\fftfilt_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28123) — Создать FIR-фильтр на основе FFT с внешними коэффициентами.
- [`audio\dsp\fftfilt_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28137) — Удалить фильтр и освободить всю внутреннюю память.
- [`audio\dsp\fftfilt_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28149) — Обработать блок с внутренними буфером и коэффициентами фильтра; `_x` и `_y` могут совпадать.
- [`audio\dsp\fftfilt_crcf_get_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28163) — Получить длину массива внутренних коэффициентов фильтра.
- [`audio\dsp\fftfilt_crcf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28175) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\fftfilt_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28188) — Вывести сведения о фильтре в `stdout`.
- [`audio\dsp\fftfilt_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28200) — Сбросить внутренний буфер фильтра.
- [`audio\dsp\fftfilt_crcf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28212) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\fftfilt_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28225) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\fftfilt_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28237) — Создать FIR-фильтр на основе FFT с внешними коэффициентами.
- [`audio\dsp\fftfilt_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28251) — Удалить фильтр и освободить всю внутреннюю память.
- [`audio\dsp\fftfilt_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28263) — Обработать блок с внутренними буфером и коэффициентами фильтра; `_x` и `_y` могут совпадать.
- [`audio\dsp\fftfilt_rrrf_get_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28277) — Получить длину массива внутренних коэффициентов фильтра.
- [`audio\dsp\fftfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28289) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\fftfilt_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28302) — Вывести сведения о фильтре в `stdout`.
- [`audio\dsp\fftfilt_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28314) — Сбросить внутренний буфер фильтра.
- [`audio\dsp\fftfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28326) — Задать масштаб выходных данных фильтра.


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

- [`audio\dsp\spgramcf_clear`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49612) — Сбросить внутреннее состояние, сохранив внутренний буфер.
- [`audio\dsp\spgramcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49624) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\spgramcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49636) — Создать периодограмму с полным набором параметров.
- [`audio\dsp\spgramcf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49651) — Создать периодограмму с заданным размером преобразования, окном Kaiser–Bessel длины `_nfft/2` и шагом `_nfft/4`.
- [`audio\dsp\spgramcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49663) — Удалить периодограмму и освободить всю внутреннюю память.
- [`audio\dsp\spgramcf_estimate_psd`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49675) — Оценить спектр входного сигнала с помощью временного объекта.
- [`audio\dsp\spgramcf_export_gnuplot`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49690) — Выгрузить самостоятельный файл gnuplot со спектром; вернуть `0` при успехе, ненулевое значение при ошибке.
- [`audio\dsp\spgramcf_get_alpha`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49703) — Получить ширину полосы фильтра накопления квадратов модулей независимых преобразований.
- [`audio\dsp\spgramcf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49715) — Получить интервал между преобразованиями.
- [`audio\dsp\spgramcf_get_nfft`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49727) — Получить размер преобразования FFT.
- [`audio\dsp\spgramcf_get_num_samples`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49739) — Получить число отсчётов, обработанных после сброса.
- [`audio\dsp\spgramcf_get_num_samples_total`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49751) — Получить число отсчётов, обработанных с момента создания объекта.
- [`audio\dsp\spgramcf_get_num_transforms`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49763) — Получить число преобразований после сброса.
- [`audio\dsp\spgramcf_get_num_transforms_total`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49775) — Получить число преобразований с момента создания объекта.
- [`audio\dsp\spgramcf_get_psd`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49787) — Вычислить периодограмму текущего буфера со сдвигом FFT и значениями в децибелах.
- [`audio\dsp\spgramcf_get_psd_mag`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49800) — Вычислить периодограмму текущего буфера со сдвигом FFT и линейными значениями.
- [`audio\dsp\spgramcf_get_window_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49813) — Получить длину входного окна сглаживания.
- [`audio\dsp\spgramcf_get_wtype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49825) — Получить тип окна оценки спектра.
- [`audio\dsp\spgramcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49837) — Вывести внутреннее состояние объекта в `stdout`.
- [`audio\dsp\spgramcf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49849) — Добавить один отсчёт в объект, выполнив внутреннее преобразование при необходимости.
- [`audio\dsp\spgramcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49862) — Полностью вернуть объект в исходное состояние.
- [`audio\dsp\spgramcf_set_alpha`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49874) — Задать ширину полосы фильтра накопления квадратов модулей независимых преобразований.
- [`audio\dsp\spgramcf_set_freq`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49887) — Задать центральную частоту принятого сигнала.
- [`audio\dsp\spgramcf_set_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49900) — Задать частоту отсчётов принятого сигнала.
- [`audio\dsp\spgramcf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49913) — Записать блок отсчётов в объект, выполняя внутреннее преобразование по необходимости.
- [`audio\dsp\spgramf_clear`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49927) — Сбросить внутреннее состояние, сохранив внутренний буфер.
- [`audio\dsp\spgramf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49939) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\spgramf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49951) — Создать периодограмму с полным набором параметров.
- [`audio\dsp\spgramf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49966) — Создать периодограмму с заданным размером преобразования, окном Kaiser–Bessel длины `_nfft/2` и шагом `_nfft/4`.
- [`audio\dsp\spgramf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49978) — Удалить периодограмму и освободить всю внутреннюю память.
- [`audio\dsp\spgramf_estimate_psd`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49990) — Оценить спектр входного сигнала с помощью временного объекта.
- [`audio\dsp\spgramf_export_gnuplot`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50005) — Выгрузить самостоятельный файл gnuplot со спектром; вернуть `0` при успехе, ненулевое значение при ошибке.
- [`audio\dsp\spgramf_get_alpha`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50018) — Получить ширину полосы фильтра накопления квадратов модулей независимых преобразований.
- [`audio\dsp\spgramf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50030) — Получить интервал между преобразованиями.
- [`audio\dsp\spgramf_get_nfft`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50042) — Получить размер преобразования FFT.
- [`audio\dsp\spgramf_get_num_samples`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50054) — Получить число отсчётов, обработанных после сброса.
- [`audio\dsp\spgramf_get_num_samples_total`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50066) — Получить число отсчётов, обработанных с момента создания объекта.
- [`audio\dsp\spgramf_get_num_transforms`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50078) — Получить число преобразований после сброса.
- [`audio\dsp\spgramf_get_num_transforms_total`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50090) — Получить число преобразований с момента создания объекта.
- [`audio\dsp\spgramf_get_psd`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50102) — Вычислить периодограмму текущего буфера со сдвигом FFT и значениями в децибелах.
- [`audio\dsp\spgramf_get_psd_mag`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50115) — Вычислить периодограмму текущего буфера со сдвигом FFT и линейными значениями.
- [`audio\dsp\spgramf_get_window_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50128) — Получить длину входного окна сглаживания.
- [`audio\dsp\spgramf_get_wtype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50140) — Получить тип окна оценки спектра.
- [`audio\dsp\spgramf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50152) — Вывести внутреннее состояние объекта в `stdout`.
- [`audio\dsp\spgramf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50164) — Добавить один отсчёт в объект, выполнив внутреннее преобразование при необходимости.
- [`audio\dsp\spgramf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50177) — Полностью вернуть объект в исходное состояние.
- [`audio\dsp\spgramf_set_alpha`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50189) — Задать ширину полосы фильтра накопления квадратов модулей независимых преобразований.
- [`audio\dsp\spgramf_set_freq`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50202) — Задать центральную частоту принятого сигнала.
- [`audio\dsp\spgramf_set_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50215) — Задать частоту отсчётов принятого сигнала.
- [`audio\dsp\spgramf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50228) — Записать блок отсчётов в объект, выполняя внутреннее преобразование по необходимости.


<a id="family-dsp-spwaterfall"></a>
### Спектр во времени

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_nfft`, `_window_len`, `_delay`, `_wtype` | Размер FFT, длина окна, шаг между спектрами в отсчётах и тип окна. |
| `_x`, `_n` | Входные отсчёты и число отсчётов блока. |
| `_freq`, `_rate` | Центральная частота и частота дискретизации для подписей шкалы. |
| `_base`, `_commands`, `_width`, `_height`, `_time` | Параметры вывода спектрограммы: имя файла, команды оформления, размер изображения и число сохраняемых временных срезов. |

- [`audio\dsp\spwaterfallcf_clear`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50242) — Сбросить внутреннее состояние, сохранив внутренний буфер.
- [`audio\dsp\spwaterfallcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50254) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\spwaterfallcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50266) — Создать спектральную диаграмму с полным набором параметров.
- [`audio\dsp\spwaterfallcf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50282) — Создать спектральную диаграмму с окном Kaiser–Bessel и параметрами по умолчанию.
- [`audio\dsp\spwaterfallcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50295) — Удалить спектральную диаграмму и освободить всю внутреннюю память.
- [`audio\dsp\spwaterfallcf_export`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50307) — Выгрузить набор файлов для построения графиков.
- [`audio\dsp\spwaterfallcf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50320) — Получить интервал между преобразованиями оценки спектра.
- [`audio\dsp\spwaterfallcf_get_num_freq`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50332) — Получить размер FFT — число столбцов спектральной плотности мощности.
- [`audio\dsp\spwaterfallcf_get_num_samples_total`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50344) — Получить число отсчётов, обработанных с момента создания объекта.
- [`audio\dsp\spwaterfallcf_get_num_time`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50356) — Получить число накопленных FFT — число строк спектральной плотности мощности.
- [`audio\dsp\spwaterfallcf_get_psd`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50368) — Получить спектральную плотность мощности размера `nfft × time`.
- [`audio\dsp\spwaterfallcf_get_window_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50380) — Получить длину окна оценки спектра.
- [`audio\dsp\spwaterfallcf_get_wtype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50392) — Получить тип окна оценки спектра.
- [`audio\dsp\spwaterfallcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50404) — Вывести внутреннее состояние объекта в `stdout`.
- [`audio\dsp\spwaterfallcf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50416) — Добавить один отсчёт в объект, выполнив внутреннее преобразование при необходимости.
- [`audio\dsp\spwaterfallcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50429) — Полностью вернуть объект в исходное состояние.
- [`audio\dsp\spwaterfallcf_set_commands`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50441) — Задать команды, выполняемые непосредственно перед `plot`.
- [`audio\dsp\spwaterfallcf_set_dims`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50454) — Задать размер области рисования.
- [`audio\dsp\spwaterfallcf_set_freq`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50468) — Задать центральную частоту принятого сигнала.
- [`audio\dsp\spwaterfallcf_set_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50481) — Задать частоту отсчётов принятого сигнала.
- [`audio\dsp\spwaterfallcf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50494) — Записать блок отсчётов в объект, выполняя внутреннее преобразование по необходимости.
- [`audio\dsp\spwaterfallf_clear`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50508) — Сбросить внутреннее состояние, сохранив внутренний буфер.
- [`audio\dsp\spwaterfallf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50520) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\spwaterfallf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50532) — Создать спектральную диаграмму с полным набором параметров.
- [`audio\dsp\spwaterfallf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50548) — Создать спектральную диаграмму с окном Kaiser–Bessel и параметрами по умолчанию.
- [`audio\dsp\spwaterfallf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50561) — Удалить спектральную диаграмму и освободить всю внутреннюю память.
- [`audio\dsp\spwaterfallf_export`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50573) — Выгрузить набор файлов для построения графиков.
- [`audio\dsp\spwaterfallf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50586) — Получить интервал между преобразованиями оценки спектра.
- [`audio\dsp\spwaterfallf_get_num_freq`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50598) — Получить размер FFT — число столбцов спектральной плотности мощности.
- [`audio\dsp\spwaterfallf_get_num_samples_total`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50610) — Получить число отсчётов, обработанных с момента создания объекта.
- [`audio\dsp\spwaterfallf_get_num_time`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50622) — Получить число накопленных FFT — число строк спектральной плотности мощности.
- [`audio\dsp\spwaterfallf_get_psd`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50634) — Получить спектральную плотность мощности размера `nfft × time`.
- [`audio\dsp\spwaterfallf_get_window_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50646) — Получить длину окна оценки спектра.
- [`audio\dsp\spwaterfallf_get_wtype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50658) — Получить тип окна оценки спектра.
- [`audio\dsp\spwaterfallf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50670) — Вывести внутреннее состояние объекта в `stdout`.
- [`audio\dsp\spwaterfallf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50682) — Добавить один отсчёт в объект, выполнив внутреннее преобразование при необходимости.
- [`audio\dsp\spwaterfallf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50695) — Полностью вернуть объект в исходное состояние.
- [`audio\dsp\spwaterfallf_set_commands`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50707) — Задать команды, выполняемые непосредственно перед `plot`.
- [`audio\dsp\spwaterfallf_set_dims`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50720) — Задать размер области рисования.
- [`audio\dsp\spwaterfallf_set_freq`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50734) — Задать центральную частоту принятого сигнала.
- [`audio\dsp\spwaterfallf_set_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50747) — Задать частоту отсчётов принятого сигнала.
- [`audio\dsp\spwaterfallf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50760) — Записать блок отсчётов в объект, выполняя внутреннее преобразование по необходимости.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
