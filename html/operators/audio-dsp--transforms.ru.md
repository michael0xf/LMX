# Спектральные преобразования

Спектральные преобразования — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

FFT переводит блок между временным и частотным представлениями. Анализаторы спектра накапливают оценки по последовательным блокам; спектрограмма и waterfall дополнительно связывают спектр со временем.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L5157) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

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

- [`audio\dsp\asgramcf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L46119) — Отключить автоматическое масштабирование отображения по оценке уровня шума.
- [`audio\dsp\asgramcf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L46120) — Включить автоматическое масштабирование отображения по оценке уровня шума.
- [`audio\dsp\asgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46121) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\asgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L46122) — Создать объект `asgram` размера `_nfft`.
- [`audio\dsp\asgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46123) — Удалить `asgram` и освободить всю внутреннюю память.
- [`audio\dsp\asgramcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46124) — Вычислить периодограмму текущего буфера и вернуть строку ASCII, максимальное значение и его частоту.
- [`audio\dsp\asgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L46125) — Вычислить периодограмму текущего буфера и вывести её в стандартном формате в `stdout`.
- [`audio\dsp\asgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L46126) — Добавить один отсчёт в `asgram`, выполнив внутреннее преобразование при необходимости.
- [`audio\dsp\asgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46127) — Сбросить внутреннее состояние `asgram`.
- [`audio\dsp\asgramcf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L46128) — Задать десять символов отображения по возрастанию интенсивности.
- [`audio\dsp\asgramcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L46129) — Задать масштаб и смещение спектрограммы в децибелах для отображения.
- [`audio\dsp\asgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L46130) — Записать блок отсчётов в `asgram`, выполняя внутренние преобразования по необходимости.
- [`audio\dsp\asgramf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L46131) — Отключить автоматическое масштабирование отображения по оценке уровня шума.
- [`audio\dsp\asgramf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L46132) — Включить автоматическое масштабирование отображения по оценке уровня шума.
- [`audio\dsp\asgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46133) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\asgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L46134) — Создать объект `asgram` размера `_nfft`.
- [`audio\dsp\asgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46135) — Удалить `asgram` и освободить всю внутреннюю память.
- [`audio\dsp\asgramf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46136) — Вычислить периодограмму текущего буфера и вернуть строку ASCII, максимальное значение и его частоту.
- [`audio\dsp\asgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L46137) — Вычислить периодограмму текущего буфера и вывести её в стандартном формате в `stdout`.
- [`audio\dsp\asgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L46138) — Добавить один отсчёт в `asgram`, выполнив внутреннее преобразование при необходимости.
- [`audio\dsp\asgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46139) — Сбросить внутреннее состояние `asgram`.
- [`audio\dsp\asgramf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L46140) — Задать десять символов отображения по возрастанию интенсивности.
- [`audio\dsp\asgramf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L46141) — Задать масштаб и смещение спектрограммы в децибелах для отображения.
- [`audio\dsp\asgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L46142) — Записать блок отсчётов в `asgram`, выполняя внутренние преобразования по необходимости.


<a id="family-dsp-fft"></a>
### Преобразование Fourier

| Аргументы | Назначение и использование |
| --- | --- |
| `_p` | Подготовленный план FFT, сохраняемый между вычислениями. |
| `_n`, `_x`, `_y` | Длина преобразования и входной/выходной массивы соответствующего типа. |
| `_dir`, `_type`, `_flags` | Направление FFT либо тип вещественного преобразования и флаги планирования. |

- [`audio\dsp\fft_create_plan`](../../docs/core_catalog/bindings/audio.lm2#L46542) — Создать обычное одномерное комплексное преобразование.
- [`audio\dsp\fft_create_plan_r2r_1d`](../../docs/core_catalog/bindings/audio.lm2#L46543) — Создать одномерное преобразование вещественных данных в вещественные.
- [`audio\dsp\fft_destroy_plan`](../../docs/core_catalog/bindings/audio.lm2#L46544) — Удалить преобразование и освободить всю внутреннюю память.
- [`audio\dsp\fft_execute`](../../docs/core_catalog/bindings/audio.lm2#L46545) — Преобразовать назначенный входной буфер и записать результат в назначенный выходной буфер.
- [`audio\dsp\fft_free`](../../docs/core_catalog/bindings/audio.lm2#L46546) — Освободить одномерный массив, выделенный `fft_malloc`.
- [`audio\dsp\fft_malloc`](../../docs/core_catalog/bindings/audio.lm2#L46547) — Выделить одномерный массив аналогично `malloc`.
- [`audio\dsp\fft_print_plan`](../../docs/core_catalog/bindings/audio.lm2#L46548) — Вывести план преобразования и внутреннюю стратегию в `stdout`.
- [`audio\dsp\fft_r2r_1d_run`](../../docs/core_catalog/bindings/audio.lm2#L46549) — Выполнить одномерное вещественное FFT на `n` точках, создав план внутри вызова.
- [`audio\dsp\fft_run`](../../docs/core_catalog/bindings/audio.lm2#L46550) — Выполнить FFT на `n` точках, создав план внутри вызова.
- [`audio\dsp\fft_shift`](../../docs/core_catalog/bindings/audio.lm2#L46551) — Выполнить FFT-сдвиг `_n` элементов за время `O(n)` с памятью `O(1)`.
- [`audio\dsp\liquid_fftwf_cleanup_wrapper`](../../docs/core_catalog/bindings/audio.lm2#L47240) — Освободить постоянные данные планировщика FFTW, если используется эта библиотека.


<a id="family-dsp-fftfilt"></a>
### Блочная фильтрация через FFT

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_h`, `_h_len` | Коэффициенты фильтра и число коэффициентов. |
| `_x`, `_y`, `_n` | Блоки входа и выхода по `_n` отсчётов; `_n` выбирается при создании FFT-фильтра. |
| `_scale` | Множитель выходных отсчётов: значение для `set_scale`, место для результата `get_scale`. |

- [`audio\dsp\fftfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46552) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\fftfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L46553) — Создать FIR-фильтр на основе FFT с внешними коэффициентами.
- [`audio\dsp\fftfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46554) — Удалить фильтр и освободить всю внутреннюю память.
- [`audio\dsp\fftfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46555) — Обработать блок с внутренними буфером и коэффициентами фильтра; `_x` и `_y` могут совпадать.
- [`audio\dsp\fftfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L46556) — Получить длину массива внутренних коэффициентов фильтра.
- [`audio\dsp\fftfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L46557) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\fftfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L46558) — Вывести сведения о фильтре в `stdout`.
- [`audio\dsp\fftfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46559) — Сбросить внутренний буфер фильтра.
- [`audio\dsp\fftfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L46560) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\fftfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46561) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\fftfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L46562) — Создать FIR-фильтр на основе FFT с внешними коэффициентами.
- [`audio\dsp\fftfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46563) — Удалить фильтр и освободить всю внутреннюю память.
- [`audio\dsp\fftfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46564) — Обработать блок с внутренними буфером и коэффициентами фильтра; `_x` и `_y` могут совпадать.
- [`audio\dsp\fftfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L46565) — Получить длину массива внутренних коэффициентов фильтра.
- [`audio\dsp\fftfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L46566) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\fftfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L46567) — Вывести сведения о фильтре в `stdout`.
- [`audio\dsp\fftfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46568) — Сбросить внутренний буфер фильтра.
- [`audio\dsp\fftfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L46569) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\fftfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46570) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\fftfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L46571) — Создать FIR-фильтр на основе FFT с внешними коэффициентами.
- [`audio\dsp\fftfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46572) — Удалить фильтр и освободить всю внутреннюю память.
- [`audio\dsp\fftfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46573) — Обработать блок с внутренними буфером и коэффициентами фильтра; `_x` и `_y` могут совпадать.
- [`audio\dsp\fftfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L46574) — Получить длину массива внутренних коэффициентов фильтра.
- [`audio\dsp\fftfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L46575) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\fftfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L46576) — Вывести сведения о фильтре в `stdout`.
- [`audio\dsp\fftfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46577) — Сбросить внутренний буфер фильтра.
- [`audio\dsp\fftfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L46578) — Задать масштаб выходных данных фильтра.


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

- [`audio\dsp\spgramcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L48167) — Сбросить внутреннее состояние, сохранив внутренний буфер.
- [`audio\dsp\spgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L48168) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\spgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L48169) — Создать периодограмму с полным набором параметров.
- [`audio\dsp\spgramcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L48170) — Создать периодограмму с заданным размером преобразования, окном Kaiser–Bessel длины `_nfft/2` и шагом `_nfft/4`.
- [`audio\dsp\spgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L48171) — Удалить периодограмму и освободить всю внутреннюю память.
- [`audio\dsp\spgramcf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L48172) — Оценить спектр входного сигнала с помощью временного объекта.
- [`audio\dsp\spgramcf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L48173) — Выгрузить самостоятельный файл gnuplot со спектром; вернуть `0` при успехе, ненулевое значение при ошибке.
- [`audio\dsp\spgramcf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L48174) — Получить ширину полосы фильтра накопления квадратов модулей независимых преобразований.
- [`audio\dsp\spgramcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L48175) — Получить интервал между преобразованиями.
- [`audio\dsp\spgramcf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L48176) — Получить размер преобразования FFT.
- [`audio\dsp\spgramcf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L48177) — Получить число отсчётов, обработанных после сброса.
- [`audio\dsp\spgramcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L48178) — Получить число отсчётов, обработанных с момента создания объекта.
- [`audio\dsp\spgramcf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L48179) — Получить число преобразований после сброса.
- [`audio\dsp\spgramcf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L48180) — Получить число преобразований с момента создания объекта.
- [`audio\dsp\spgramcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L48181) — Вычислить периодограмму текущего буфера со сдвигом FFT и значениями в децибелах.
- [`audio\dsp\spgramcf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L48182) — Вычислить периодограмму текущего буфера со сдвигом FFT и линейными значениями.
- [`audio\dsp\spgramcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L48183) — Получить длину входного окна сглаживания.
- [`audio\dsp\spgramcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L48184) — Получить тип окна оценки спектра.
- [`audio\dsp\spgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L48185) — Вывести внутреннее состояние объекта в `stdout`.
- [`audio\dsp\spgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L48186) — Добавить один отсчёт в объект, выполнив внутреннее преобразование при необходимости.
- [`audio\dsp\spgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L48187) — Полностью вернуть объект в исходное состояние.
- [`audio\dsp\spgramcf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L48188) — Задать ширину полосы фильтра накопления квадратов модулей независимых преобразований.
- [`audio\dsp\spgramcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L48189) — Задать центральную частоту принятого сигнала.
- [`audio\dsp\spgramcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L48190) — Задать частоту отсчётов принятого сигнала.
- [`audio\dsp\spgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L48191) — Записать блок отсчётов в объект, выполняя внутреннее преобразование по необходимости.
- [`audio\dsp\spgramf_clear`](../../docs/core_catalog/bindings/audio.lm2#L48192) — Сбросить внутреннее состояние, сохранив внутренний буфер.
- [`audio\dsp\spgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L48193) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\spgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L48194) — Создать периодограмму с полным набором параметров.
- [`audio\dsp\spgramf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L48195) — Создать периодограмму с заданным размером преобразования, окном Kaiser–Bessel длины `_nfft/2` и шагом `_nfft/4`.
- [`audio\dsp\spgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L48196) — Удалить периодограмму и освободить всю внутреннюю память.
- [`audio\dsp\spgramf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L48197) — Оценить спектр входного сигнала с помощью временного объекта.
- [`audio\dsp\spgramf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L48198) — Выгрузить самостоятельный файл gnuplot со спектром; вернуть `0` при успехе, ненулевое значение при ошибке.
- [`audio\dsp\spgramf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L48199) — Получить ширину полосы фильтра накопления квадратов модулей независимых преобразований.
- [`audio\dsp\spgramf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L48200) — Получить интервал между преобразованиями.
- [`audio\dsp\spgramf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L48201) — Получить размер преобразования FFT.
- [`audio\dsp\spgramf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L48202) — Получить число отсчётов, обработанных после сброса.
- [`audio\dsp\spgramf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L48203) — Получить число отсчётов, обработанных с момента создания объекта.
- [`audio\dsp\spgramf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L48204) — Получить число преобразований после сброса.
- [`audio\dsp\spgramf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L48205) — Получить число преобразований с момента создания объекта.
- [`audio\dsp\spgramf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L48206) — Вычислить периодограмму текущего буфера со сдвигом FFT и значениями в децибелах.
- [`audio\dsp\spgramf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L48207) — Вычислить периодограмму текущего буфера со сдвигом FFT и линейными значениями.
- [`audio\dsp\spgramf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L48208) — Получить длину входного окна сглаживания.
- [`audio\dsp\spgramf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L48209) — Получить тип окна оценки спектра.
- [`audio\dsp\spgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L48210) — Вывести внутреннее состояние объекта в `stdout`.
- [`audio\dsp\spgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L48211) — Добавить один отсчёт в объект, выполнив внутреннее преобразование при необходимости.
- [`audio\dsp\spgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L48212) — Полностью вернуть объект в исходное состояние.
- [`audio\dsp\spgramf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L48213) — Задать ширину полосы фильтра накопления квадратов модулей независимых преобразований.
- [`audio\dsp\spgramf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L48214) — Задать центральную частоту принятого сигнала.
- [`audio\dsp\spgramf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L48215) — Задать частоту отсчётов принятого сигнала.
- [`audio\dsp\spgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L48216) — Записать блок отсчётов в объект, выполняя внутреннее преобразование по необходимости.


<a id="family-dsp-spwaterfall"></a>
### Спектр во времени

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_nfft`, `_window_len`, `_delay`, `_wtype` | Размер FFT, длина окна, шаг между спектрами в отсчётах и тип окна. |
| `_x`, `_n` | Входные отсчёты и число отсчётов блока. |
| `_freq`, `_rate` | Центральная частота и частота дискретизации для подписей шкалы. |
| `_base`, `_commands`, `_width`, `_height`, `_time` | Параметры вывода спектрограммы: имя файла, команды оформления, размер изображения и число сохраняемых временных срезов. |

- [`audio\dsp\spwaterfallcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L48217) — Сбросить внутреннее состояние, сохранив внутренний буфер.
- [`audio\dsp\spwaterfallcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L48218) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\spwaterfallcf_create`](../../docs/core_catalog/bindings/audio.lm2#L48219) — Создать спектральную диаграмму с полным набором параметров.
- [`audio\dsp\spwaterfallcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L48220) — Создать спектральную диаграмму с окном Kaiser–Bessel и параметрами по умолчанию.
- [`audio\dsp\spwaterfallcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L48221) — Удалить спектральную диаграмму и освободить всю внутреннюю память.
- [`audio\dsp\spwaterfallcf_export`](../../docs/core_catalog/bindings/audio.lm2#L48222) — Выгрузить набор файлов для построения графиков.
- [`audio\dsp\spwaterfallcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L48223) — Получить интервал между преобразованиями оценки спектра.
- [`audio\dsp\spwaterfallcf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L48224) — Получить размер FFT — число столбцов спектральной плотности мощности.
- [`audio\dsp\spwaterfallcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L48225) — Получить число отсчётов, обработанных с момента создания объекта.
- [`audio\dsp\spwaterfallcf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L48226) — Получить число накопленных FFT — число строк спектральной плотности мощности.
- [`audio\dsp\spwaterfallcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L48227) — Получить спектральную плотность мощности размера `nfft × time`.
- [`audio\dsp\spwaterfallcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L48228) — Получить длину окна оценки спектра.
- [`audio\dsp\spwaterfallcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L48229) — Получить тип окна оценки спектра.
- [`audio\dsp\spwaterfallcf_print`](../../docs/core_catalog/bindings/audio.lm2#L48230) — Вывести внутреннее состояние объекта в `stdout`.
- [`audio\dsp\spwaterfallcf_push`](../../docs/core_catalog/bindings/audio.lm2#L48231) — Добавить один отсчёт в объект, выполнив внутреннее преобразование при необходимости.
- [`audio\dsp\spwaterfallcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L48232) — Полностью вернуть объект в исходное состояние.
- [`audio\dsp\spwaterfallcf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L48233) — Задать команды, выполняемые непосредственно перед `plot`.
- [`audio\dsp\spwaterfallcf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L48234) — Задать размер области рисования.
- [`audio\dsp\spwaterfallcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L48235) — Задать центральную частоту принятого сигнала.
- [`audio\dsp\spwaterfallcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L48236) — Задать частоту отсчётов принятого сигнала.
- [`audio\dsp\spwaterfallcf_write`](../../docs/core_catalog/bindings/audio.lm2#L48237) — Записать блок отсчётов в объект, выполняя внутреннее преобразование по необходимости.
- [`audio\dsp\spwaterfallf_clear`](../../docs/core_catalog/bindings/audio.lm2#L48238) — Сбросить внутреннее состояние, сохранив внутренний буфер.
- [`audio\dsp\spwaterfallf_copy`](../../docs/core_catalog/bindings/audio.lm2#L48239) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\spwaterfallf_create`](../../docs/core_catalog/bindings/audio.lm2#L48240) — Создать спектральную диаграмму с полным набором параметров.
- [`audio\dsp\spwaterfallf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L48241) — Создать спектральную диаграмму с окном Kaiser–Bessel и параметрами по умолчанию.
- [`audio\dsp\spwaterfallf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L48242) — Удалить спектральную диаграмму и освободить всю внутреннюю память.
- [`audio\dsp\spwaterfallf_export`](../../docs/core_catalog/bindings/audio.lm2#L48243) — Выгрузить набор файлов для построения графиков.
- [`audio\dsp\spwaterfallf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L48244) — Получить интервал между преобразованиями оценки спектра.
- [`audio\dsp\spwaterfallf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L48245) — Получить размер FFT — число столбцов спектральной плотности мощности.
- [`audio\dsp\spwaterfallf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L48246) — Получить число отсчётов, обработанных с момента создания объекта.
- [`audio\dsp\spwaterfallf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L48247) — Получить число накопленных FFT — число строк спектральной плотности мощности.
- [`audio\dsp\spwaterfallf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L48248) — Получить спектральную плотность мощности размера `nfft × time`.
- [`audio\dsp\spwaterfallf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L48249) — Получить длину окна оценки спектра.
- [`audio\dsp\spwaterfallf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L48250) — Получить тип окна оценки спектра.
- [`audio\dsp\spwaterfallf_print`](../../docs/core_catalog/bindings/audio.lm2#L48251) — Вывести внутреннее состояние объекта в `stdout`.
- [`audio\dsp\spwaterfallf_push`](../../docs/core_catalog/bindings/audio.lm2#L48252) — Добавить один отсчёт в объект, выполнив внутреннее преобразование при необходимости.
- [`audio\dsp\spwaterfallf_reset`](../../docs/core_catalog/bindings/audio.lm2#L48253) — Полностью вернуть объект в исходное состояние.
- [`audio\dsp\spwaterfallf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L48254) — Задать команды, выполняемые непосредственно перед `plot`.
- [`audio\dsp\spwaterfallf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L48255) — Задать размер области рисования.
- [`audio\dsp\spwaterfallf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L48256) — Задать центральную частоту принятого сигнала.
- [`audio\dsp\spwaterfallf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L48257) — Задать частоту отсчётов принятого сигнала.
- [`audio\dsp\spwaterfallf_write`](../../docs/core_catalog/bindings/audio.lm2#L48258) — Записать блок отсчётов в объект, выполняя внутреннее преобразование по необходимости.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
