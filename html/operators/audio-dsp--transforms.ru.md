# Спектральные преобразования

Спектральные преобразования — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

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

- `audio\dsp\asgramcf_autoscale_disable` — Отключить автоматическое масштабирование отображения по оценке уровня шума.
- `audio\dsp\asgramcf_autoscale_enable` — Включить автоматическое масштабирование отображения по оценке уровня шума.
- `audio\dsp\asgramcf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\asgramcf_create` — Создать объект `asgram` размера `_nfft`.
- `audio\dsp\asgramcf_destroy` — Удалить `asgram` и освободить всю внутреннюю память.
- `audio\dsp\asgramcf_execute` — Вычислить периодограмму текущего буфера и вернуть строку ASCII, максимальное значение и его частоту.
- `audio\dsp\asgramcf_print` — Вычислить периодограмму текущего буфера и вывести её в стандартном формате в `stdout`.
- `audio\dsp\asgramcf_push` — Добавить один отсчёт в `asgram`, выполнив внутреннее преобразование при необходимости.
- `audio\dsp\asgramcf_reset` — Сбросить внутреннее состояние `asgram`.
- `audio\dsp\asgramcf_set_display` — Задать десять символов отображения по возрастанию интенсивности.
- `audio\dsp\asgramcf_set_scale` — Задать масштаб и смещение спектрограммы в децибелах для отображения.
- `audio\dsp\asgramcf_write` — Записать блок отсчётов в `asgram`, выполняя внутренние преобразования по необходимости.
- `audio\dsp\asgramf_autoscale_disable` — Отключить автоматическое масштабирование отображения по оценке уровня шума.
- `audio\dsp\asgramf_autoscale_enable` — Включить автоматическое масштабирование отображения по оценке уровня шума.
- `audio\dsp\asgramf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\asgramf_create` — Создать объект `asgram` размера `_nfft`.
- `audio\dsp\asgramf_destroy` — Удалить `asgram` и освободить всю внутреннюю память.
- `audio\dsp\asgramf_execute` — Вычислить периодограмму текущего буфера и вернуть строку ASCII, максимальное значение и его частоту.
- `audio\dsp\asgramf_print` — Вычислить периодограмму текущего буфера и вывести её в стандартном формате в `stdout`.
- `audio\dsp\asgramf_push` — Добавить один отсчёт в `asgram`, выполнив внутреннее преобразование при необходимости.
- `audio\dsp\asgramf_reset` — Сбросить внутреннее состояние `asgram`.
- `audio\dsp\asgramf_set_display` — Задать десять символов отображения по возрастанию интенсивности.
- `audio\dsp\asgramf_set_scale` — Задать масштаб и смещение спектрограммы в децибелах для отображения.
- `audio\dsp\asgramf_write` — Записать блок отсчётов в `asgram`, выполняя внутренние преобразования по необходимости.


<a id="family-dsp-fft"></a>
### Преобразование Fourier

- `audio\dsp\fft_create_plan` — Создать обычное одномерное комплексное преобразование.
- `audio\dsp\fft_create_plan_r2r_1d` — Создать одномерное преобразование вещественных данных в вещественные.
- `audio\dsp\fft_destroy_plan` — Удалить преобразование и освободить всю внутреннюю память.
- `audio\dsp\fft_execute` — Преобразовать назначенный входной буфер и записать результат в назначенный выходной буфер.
- `audio\dsp\fft_free` — Освободить одномерный массив, выделенный `fft_malloc`.
- `audio\dsp\fft_malloc` — Выделить одномерный массив аналогично `malloc`.
- `audio\dsp\fft_print_plan` — Вывести план преобразования и внутреннюю стратегию в `stdout`.
- `audio\dsp\fft_r2r_1d_run` — Выполнить одномерное вещественное FFT на `n` точках, создав план внутри вызова.
- `audio\dsp\fft_run` — Выполнить FFT на `n` точках, создав план внутри вызова.
- `audio\dsp\fft_shift` — Выполнить FFT-сдвиг `_n` элементов за время `O(n)` с памятью `O(1)`.
- `audio\dsp\liquid_fftwf_cleanup_wrapper` — Освободить постоянные данные планировщика FFTW, если используется эта библиотека.


<a id="family-dsp-fftfilt"></a>
### Блочная фильтрация через FFT

- `audio\dsp\fftfilt_cccf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\fftfilt_cccf_create` — Создать FIR-фильтр на основе FFT с внешними коэффициентами.
- `audio\dsp\fftfilt_cccf_destroy` — Удалить фильтр и освободить всю внутреннюю память.
- `audio\dsp\fftfilt_cccf_execute` — Обработать блок с внутренними буфером и коэффициентами фильтра; `_x` и `_y` могут совпадать.
- `audio\dsp\fftfilt_cccf_get_length` — Получить длину массива внутренних коэффициентов фильтра.
- `audio\dsp\fftfilt_cccf_get_scale` — Получить масштаб выходных данных фильтра.
- `audio\dsp\fftfilt_cccf_print` — Вывести сведения о фильтре в `stdout`.
- `audio\dsp\fftfilt_cccf_reset` — Сбросить внутренний буфер фильтра.
- `audio\dsp\fftfilt_cccf_set_scale` — Задать масштаб выходных данных фильтра.
- `audio\dsp\fftfilt_crcf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\fftfilt_crcf_create` — Создать FIR-фильтр на основе FFT с внешними коэффициентами.
- `audio\dsp\fftfilt_crcf_destroy` — Удалить фильтр и освободить всю внутреннюю память.
- `audio\dsp\fftfilt_crcf_execute` — Обработать блок с внутренними буфером и коэффициентами фильтра; `_x` и `_y` могут совпадать.
- `audio\dsp\fftfilt_crcf_get_length` — Получить длину массива внутренних коэффициентов фильтра.
- `audio\dsp\fftfilt_crcf_get_scale` — Получить масштаб выходных данных фильтра.
- `audio\dsp\fftfilt_crcf_print` — Вывести сведения о фильтре в `stdout`.
- `audio\dsp\fftfilt_crcf_reset` — Сбросить внутренний буфер фильтра.
- `audio\dsp\fftfilt_crcf_set_scale` — Задать масштаб выходных данных фильтра.
- `audio\dsp\fftfilt_rrrf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\fftfilt_rrrf_create` — Создать FIR-фильтр на основе FFT с внешними коэффициентами.
- `audio\dsp\fftfilt_rrrf_destroy` — Удалить фильтр и освободить всю внутреннюю память.
- `audio\dsp\fftfilt_rrrf_execute` — Обработать блок с внутренними буфером и коэффициентами фильтра; `_x` и `_y` могут совпадать.
- `audio\dsp\fftfilt_rrrf_get_length` — Получить длину массива внутренних коэффициентов фильтра.
- `audio\dsp\fftfilt_rrrf_get_scale` — Получить масштаб выходных данных фильтра.
- `audio\dsp\fftfilt_rrrf_print` — Вывести сведения о фильтре в `stdout`.
- `audio\dsp\fftfilt_rrrf_reset` — Сбросить внутренний буфер фильтра.
- `audio\dsp\fftfilt_rrrf_set_scale` — Задать масштаб выходных данных фильтра.


<a id="family-dsp-spgram"></a>
### Оценка спектра

- `audio\dsp\spgramcf_clear` — Сбросить внутреннее состояние, сохранив внутренний буфер.
- `audio\dsp\spgramcf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\spgramcf_create` — Создать периодограмму с полным набором параметров.
- `audio\dsp\spgramcf_create_default` — Создать периодограмму с заданным размером преобразования, окном Kaiser–Bessel длины `_nfft/2` и шагом `_nfft/4`.
- `audio\dsp\spgramcf_destroy` — Удалить периодограмму и освободить всю внутреннюю память.
- `audio\dsp\spgramcf_estimate_psd` — Оценить спектр входного сигнала с помощью временного объекта.
- `audio\dsp\spgramcf_export_gnuplot` — Выгрузить самостоятельный файл gnuplot со спектром; вернуть `0` при успехе, ненулевое значение при ошибке.
- `audio\dsp\spgramcf_get_alpha` — Получить ширину полосы фильтра накопления квадратов модулей независимых преобразований.
- `audio\dsp\spgramcf_get_delay` — Получить интервал между преобразованиями.
- `audio\dsp\spgramcf_get_nfft` — Получить размер преобразования FFT.
- `audio\dsp\spgramcf_get_num_samples` — Получить число отсчётов, обработанных после сброса.
- `audio\dsp\spgramcf_get_num_samples_total` — Получить число отсчётов, обработанных с момента создания объекта.
- `audio\dsp\spgramcf_get_num_transforms` — Получить число преобразований после сброса.
- `audio\dsp\spgramcf_get_num_transforms_total` — Получить число преобразований с момента создания объекта.
- `audio\dsp\spgramcf_get_psd` — Вычислить периодограмму текущего буфера со сдвигом FFT и значениями в децибелах.
- `audio\dsp\spgramcf_get_psd_mag` — Вычислить периодограмму текущего буфера со сдвигом FFT и линейными значениями.
- `audio\dsp\spgramcf_get_window_len` — Получить длину входного окна сглаживания.
- `audio\dsp\spgramcf_get_wtype` — Получить тип окна оценки спектра.
- `audio\dsp\spgramcf_print` — Вывести внутреннее состояние объекта в `stdout`.
- `audio\dsp\spgramcf_push` — Добавить один отсчёт в объект, выполнив внутреннее преобразование при необходимости.
- `audio\dsp\spgramcf_reset` — Полностью вернуть объект в исходное состояние.
- `audio\dsp\spgramcf_set_alpha` — Задать ширину полосы фильтра накопления квадратов модулей независимых преобразований.
- `audio\dsp\spgramcf_set_freq` — Задать центральную частоту принятого сигнала.
- `audio\dsp\spgramcf_set_rate` — Задать частоту отсчётов принятого сигнала.
- `audio\dsp\spgramcf_write` — Записать блок отсчётов в объект, выполняя внутреннее преобразование по необходимости.
- `audio\dsp\spgramf_clear` — Сбросить внутреннее состояние, сохранив внутренний буфер.
- `audio\dsp\spgramf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\spgramf_create` — Создать периодограмму с полным набором параметров.
- `audio\dsp\spgramf_create_default` — Создать периодограмму с заданным размером преобразования, окном Kaiser–Bessel длины `_nfft/2` и шагом `_nfft/4`.
- `audio\dsp\spgramf_destroy` — Удалить периодограмму и освободить всю внутреннюю память.
- `audio\dsp\spgramf_estimate_psd` — Оценить спектр входного сигнала с помощью временного объекта.
- `audio\dsp\spgramf_export_gnuplot` — Выгрузить самостоятельный файл gnuplot со спектром; вернуть `0` при успехе, ненулевое значение при ошибке.
- `audio\dsp\spgramf_get_alpha` — Получить ширину полосы фильтра накопления квадратов модулей независимых преобразований.
- `audio\dsp\spgramf_get_delay` — Получить интервал между преобразованиями.
- `audio\dsp\spgramf_get_nfft` — Получить размер преобразования FFT.
- `audio\dsp\spgramf_get_num_samples` — Получить число отсчётов, обработанных после сброса.
- `audio\dsp\spgramf_get_num_samples_total` — Получить число отсчётов, обработанных с момента создания объекта.
- `audio\dsp\spgramf_get_num_transforms` — Получить число преобразований после сброса.
- `audio\dsp\spgramf_get_num_transforms_total` — Получить число преобразований с момента создания объекта.
- `audio\dsp\spgramf_get_psd` — Вычислить периодограмму текущего буфера со сдвигом FFT и значениями в децибелах.
- `audio\dsp\spgramf_get_psd_mag` — Вычислить периодограмму текущего буфера со сдвигом FFT и линейными значениями.
- `audio\dsp\spgramf_get_window_len` — Получить длину входного окна сглаживания.
- `audio\dsp\spgramf_get_wtype` — Получить тип окна оценки спектра.
- `audio\dsp\spgramf_print` — Вывести внутреннее состояние объекта в `stdout`.
- `audio\dsp\spgramf_push` — Добавить один отсчёт в объект, выполнив внутреннее преобразование при необходимости.
- `audio\dsp\spgramf_reset` — Полностью вернуть объект в исходное состояние.
- `audio\dsp\spgramf_set_alpha` — Задать ширину полосы фильтра накопления квадратов модулей независимых преобразований.
- `audio\dsp\spgramf_set_freq` — Задать центральную частоту принятого сигнала.
- `audio\dsp\spgramf_set_rate` — Задать частоту отсчётов принятого сигнала.
- `audio\dsp\spgramf_write` — Записать блок отсчётов в объект, выполняя внутреннее преобразование по необходимости.


<a id="family-dsp-spwaterfall"></a>
### Спектр во времени

- `audio\dsp\spwaterfallcf_clear` — Сбросить внутреннее состояние, сохранив внутренний буфер.
- `audio\dsp\spwaterfallcf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\spwaterfallcf_create` — Создать спектральную диаграмму с полным набором параметров.
- `audio\dsp\spwaterfallcf_create_default` — Создать спектральную диаграмму с окном Kaiser–Bessel и параметрами по умолчанию.
- `audio\dsp\spwaterfallcf_destroy` — Удалить спектральную диаграмму и освободить всю внутреннюю память.
- `audio\dsp\spwaterfallcf_export` — Выгрузить набор файлов для построения графиков.
- `audio\dsp\spwaterfallcf_get_delay` — Получить интервал между преобразованиями оценки спектра.
- `audio\dsp\spwaterfallcf_get_num_freq` — Получить размер FFT — число столбцов спектральной плотности мощности.
- `audio\dsp\spwaterfallcf_get_num_samples_total` — Получить число отсчётов, обработанных с момента создания объекта.
- `audio\dsp\spwaterfallcf_get_num_time` — Получить число накопленных FFT — число строк спектральной плотности мощности.
- `audio\dsp\spwaterfallcf_get_psd` — Получить спектральную плотность мощности размера `nfft × time`.
- `audio\dsp\spwaterfallcf_get_window_len` — Получить длину окна оценки спектра.
- `audio\dsp\spwaterfallcf_get_wtype` — Получить тип окна оценки спектра.
- `audio\dsp\spwaterfallcf_print` — Вывести внутреннее состояние объекта в `stdout`.
- `audio\dsp\spwaterfallcf_push` — Добавить один отсчёт в объект, выполнив внутреннее преобразование при необходимости.
- `audio\dsp\spwaterfallcf_reset` — Полностью вернуть объект в исходное состояние.
- `audio\dsp\spwaterfallcf_set_commands` — Задать команды, выполняемые непосредственно перед `plot`.
- `audio\dsp\spwaterfallcf_set_dims` — Задать размер области рисования.
- `audio\dsp\spwaterfallcf_set_freq` — Задать центральную частоту принятого сигнала.
- `audio\dsp\spwaterfallcf_set_rate` — Задать частоту отсчётов принятого сигнала.
- `audio\dsp\spwaterfallcf_write` — Записать блок отсчётов в объект, выполняя внутреннее преобразование по необходимости.
- `audio\dsp\spwaterfallf_clear` — Сбросить внутреннее состояние, сохранив внутренний буфер.
- `audio\dsp\spwaterfallf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\spwaterfallf_create` — Создать спектральную диаграмму с полным набором параметров.
- `audio\dsp\spwaterfallf_create_default` — Создать спектральную диаграмму с окном Kaiser–Bessel и параметрами по умолчанию.
- `audio\dsp\spwaterfallf_destroy` — Удалить спектральную диаграмму и освободить всю внутреннюю память.
- `audio\dsp\spwaterfallf_export` — Выгрузить набор файлов для построения графиков.
- `audio\dsp\spwaterfallf_get_delay` — Получить интервал между преобразованиями оценки спектра.
- `audio\dsp\spwaterfallf_get_num_freq` — Получить размер FFT — число столбцов спектральной плотности мощности.
- `audio\dsp\spwaterfallf_get_num_samples_total` — Получить число отсчётов, обработанных с момента создания объекта.
- `audio\dsp\spwaterfallf_get_num_time` — Получить число накопленных FFT — число строк спектральной плотности мощности.
- `audio\dsp\spwaterfallf_get_psd` — Получить спектральную плотность мощности размера `nfft × time`.
- `audio\dsp\spwaterfallf_get_window_len` — Получить длину окна оценки спектра.
- `audio\dsp\spwaterfallf_get_wtype` — Получить тип окна оценки спектра.
- `audio\dsp\spwaterfallf_print` — Вывести внутреннее состояние объекта в `stdout`.
- `audio\dsp\spwaterfallf_push` — Добавить один отсчёт в объект, выполнив внутреннее преобразование при необходимости.
- `audio\dsp\spwaterfallf_reset` — Полностью вернуть объект в исходное состояние.
- `audio\dsp\spwaterfallf_set_commands` — Задать команды, выполняемые непосредственно перед `plot`.
- `audio\dsp\spwaterfallf_set_dims` — Задать размер области рисования.
- `audio\dsp\spwaterfallf_set_freq` — Задать центральную частоту принятого сигнала.
- `audio\dsp\spwaterfallf_set_rate` — Задать частоту отсчётов принятого сигнала.
- `audio\dsp\spwaterfallf_write` — Записать блок отсчётов в объект, выполняя внутреннее преобразование по необходимости.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
