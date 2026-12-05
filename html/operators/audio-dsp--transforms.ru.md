# Спектральные преобразования

Спектральные преобразования — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Группа: `audio\dsp`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | [Каталог](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx) |

<a id="purpose-transforms"></a>
## Спектральные преобразования

Преобразование сигналов и оценка их спектральных характеристик.

- [`audio\dsp\asgramcf_autoscale_disable`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L506) — Отключить автоматическое масштабирование отображения по оценке уровня шума.
- [`audio\dsp\asgramcf_autoscale_enable`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L507) — Включить автоматическое масштабирование отображения по оценке уровня шума.
- [`audio\dsp\asgramcf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L508) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\asgramcf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L509) — Создать объект `asgram` размера `_nfft`.
- [`audio\dsp\asgramcf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L510) — Удалить `asgram` и освободить всю внутреннюю память.
- [`audio\dsp\asgramcf_execute`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L511) — Вычислить периодограмму текущего буфера и вернуть строку ASCII, максимальное значение и его частоту.
- [`audio\dsp\asgramcf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L512) — Вычислить периодограмму текущего буфера и вывести её в стандартном формате в `stdout`.
- [`audio\dsp\asgramcf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L513) — Добавить один отсчёт в `asgram`, выполнив внутреннее преобразование при необходимости.
- [`audio\dsp\asgramcf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L514) — Сбросить внутреннее состояние `asgram`.
- [`audio\dsp\asgramcf_set_display`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L515) — Задать десять символов отображения по возрастанию интенсивности.
- [`audio\dsp\asgramcf_set_scale`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L516) — Задать масштаб и смещение спектрограммы в децибелах для отображения.
- [`audio\dsp\asgramcf_write`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L517) — Записать блок отсчётов в `asgram`, выполняя внутренние преобразования по необходимости.
- [`audio\dsp\asgramf_autoscale_disable`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L518) — Отключить автоматическое масштабирование отображения по оценке уровня шума.
- [`audio\dsp\asgramf_autoscale_enable`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L519) — Включить автоматическое масштабирование отображения по оценке уровня шума.
- [`audio\dsp\asgramf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L520) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\asgramf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L521) — Создать объект `asgram` размера `_nfft`.
- [`audio\dsp\asgramf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L522) — Удалить `asgram` и освободить всю внутреннюю память.
- [`audio\dsp\asgramf_execute`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L523) — Вычислить периодограмму текущего буфера и вернуть строку ASCII, максимальное значение и его частоту.
- [`audio\dsp\asgramf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L524) — Вычислить периодограмму текущего буфера и вывести её в стандартном формате в `stdout`.
- [`audio\dsp\asgramf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L525) — Добавить один отсчёт в `asgram`, выполнив внутреннее преобразование при необходимости.
- [`audio\dsp\asgramf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L526) — Сбросить внутреннее состояние `asgram`.
- [`audio\dsp\asgramf_set_display`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L527) — Задать десять символов отображения по возрастанию интенсивности.
- [`audio\dsp\asgramf_set_scale`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L528) — Задать масштаб и смещение спектрограммы в децибелах для отображения.
- [`audio\dsp\asgramf_write`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L529) — Записать блок отсчётов в `asgram`, выполняя внутренние преобразования по необходимости.
- [`audio\dsp\fft_create_plan`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L930) — Создать обычное одномерное комплексное преобразование.
- [`audio\dsp\fft_create_plan_r2r_1d`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L931) — Создать одномерное преобразование вещественных данных в вещественные.
- [`audio\dsp\fft_destroy_plan`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L932) — Удалить преобразование и освободить всю внутреннюю память.
- [`audio\dsp\fft_execute`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L933) — Преобразовать назначенный входной буфер и записать результат в назначенный выходной буфер.
- [`audio\dsp\fft_free`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L934) — Освободить одномерный массив, выделенный `fft_malloc`.
- [`audio\dsp\fft_malloc`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L935) — Выделить одномерный массив аналогично `malloc`.
- [`audio\dsp\fft_print_plan`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L936) — Вывести план преобразования и внутреннюю стратегию в `stdout`.
- [`audio\dsp\fft_r2r_1d_run`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L937) — Выполнить одномерное вещественное FFT на `n` точках, создав план внутри вызова.
- [`audio\dsp\fft_run`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L938) — Выполнить FFT на `n` точках, создав план внутри вызова.
- [`audio\dsp\fft_shift`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L939) — Выполнить FFT-сдвиг `_n` элементов за время `O(n)` с памятью `O(1)`.
- [`audio\dsp\fftfilt_cccf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L940) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\fftfilt_cccf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L941) — Создать FIR-фильтр на основе FFT с внешними коэффициентами.
- [`audio\dsp\fftfilt_cccf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L942) — Удалить фильтр и освободить всю внутреннюю память.
- [`audio\dsp\fftfilt_cccf_execute`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L943) — Обработать блок с внутренними буфером и коэффициентами фильтра; `_x` и `_y` могут совпадать.
- [`audio\dsp\fftfilt_cccf_get_length`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L944) — Получить длину массива внутренних коэффициентов фильтра.
- [`audio\dsp\fftfilt_cccf_get_scale`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L945) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\fftfilt_cccf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L946) — Вывести сведения о фильтре в `stdout`.
- [`audio\dsp\fftfilt_cccf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L947) — Сбросить внутренний буфер фильтра.
- [`audio\dsp\fftfilt_cccf_set_scale`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L948) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\fftfilt_crcf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L949) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\fftfilt_crcf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L950) — Создать FIR-фильтр на основе FFT с внешними коэффициентами.
- [`audio\dsp\fftfilt_crcf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L951) — Удалить фильтр и освободить всю внутреннюю память.
- [`audio\dsp\fftfilt_crcf_execute`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L952) — Обработать блок с внутренними буфером и коэффициентами фильтра; `_x` и `_y` могут совпадать.
- [`audio\dsp\fftfilt_crcf_get_length`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L953) — Получить длину массива внутренних коэффициентов фильтра.
- [`audio\dsp\fftfilt_crcf_get_scale`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L954) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\fftfilt_crcf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L955) — Вывести сведения о фильтре в `stdout`.
- [`audio\dsp\fftfilt_crcf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L956) — Сбросить внутренний буфер фильтра.
- [`audio\dsp\fftfilt_crcf_set_scale`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L957) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\fftfilt_rrrf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L958) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\fftfilt_rrrf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L959) — Создать FIR-фильтр на основе FFT с внешними коэффициентами.
- [`audio\dsp\fftfilt_rrrf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L960) — Удалить фильтр и освободить всю внутреннюю память.
- [`audio\dsp\fftfilt_rrrf_execute`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L961) — Обработать блок с внутренними буфером и коэффициентами фильтра; `_x` и `_y` могут совпадать.
- [`audio\dsp\fftfilt_rrrf_get_length`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L962) — Получить длину массива внутренних коэффициентов фильтра.
- [`audio\dsp\fftfilt_rrrf_get_scale`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L963) — Получить масштаб выходных данных фильтра.
- [`audio\dsp\fftfilt_rrrf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L964) — Вывести сведения о фильтре в `stdout`.
- [`audio\dsp\fftfilt_rrrf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L965) — Сбросить внутренний буфер фильтра.
- [`audio\dsp\fftfilt_rrrf_set_scale`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L966) — Задать масштаб выходных данных фильтра.
- [`audio\dsp\liquid_fftwf_cleanup_wrapper`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1635) — Освободить постоянные данные планировщика FFTW, если используется эта библиотека.
- [`audio\dsp\spgramcf_clear`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2580) — Сбросить внутреннее состояние, сохранив внутренний буфер.
- [`audio\dsp\spgramcf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2581) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\spgramcf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2582) — Создать периодограмму с полным набором параметров.
- [`audio\dsp\spgramcf_create_default`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2583) — Создать периодограмму с заданным размером преобразования, окном Kaiser–Bessel длины `_nfft/2` и шагом `_nfft/4`.
- [`audio\dsp\spgramcf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2584) — Удалить периодограмму и освободить всю внутреннюю память.
- [`audio\dsp\spgramcf_estimate_psd`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2585) — Оценить спектр входного сигнала с помощью временного объекта.
- [`audio\dsp\spgramcf_export_gnuplot`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2586) — Выгрузить самостоятельный файл gnuplot со спектром; вернуть `0` при успехе, ненулевое значение при ошибке.
- [`audio\dsp\spgramcf_get_alpha`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2587) — Получить ширину полосы фильтра накопления квадратов модулей независимых преобразований.
- [`audio\dsp\spgramcf_get_delay`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2588) — Получить интервал между преобразованиями.
- [`audio\dsp\spgramcf_get_nfft`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2589) — Получить размер преобразования FFT.
- [`audio\dsp\spgramcf_get_num_samples`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2590) — Получить число отсчётов, обработанных после сброса.
- [`audio\dsp\spgramcf_get_num_samples_total`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2591) — Получить число отсчётов, обработанных с момента создания объекта.
- [`audio\dsp\spgramcf_get_num_transforms`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2592) — Получить число преобразований после сброса.
- [`audio\dsp\spgramcf_get_num_transforms_total`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2593) — Получить число преобразований с момента создания объекта.
- [`audio\dsp\spgramcf_get_psd`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2594) — Вычислить периодограмму текущего буфера со сдвигом FFT и значениями в децибелах.
- [`audio\dsp\spgramcf_get_psd_mag`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2595) — Вычислить периодограмму текущего буфера со сдвигом FFT и линейными значениями.
- [`audio\dsp\spgramcf_get_window_len`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2596) — Получить длину входного окна сглаживания.
- [`audio\dsp\spgramcf_get_wtype`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2597) — Получить тип окна оценки спектра.
- [`audio\dsp\spgramcf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2598) — Вывести внутреннее состояние объекта в `stdout`.
- [`audio\dsp\spgramcf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2599) — Добавить один отсчёт в объект, выполнив внутреннее преобразование при необходимости.
- [`audio\dsp\spgramcf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2600) — Полностью вернуть объект в исходное состояние.
- [`audio\dsp\spgramcf_set_alpha`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2601) — Задать ширину полосы фильтра накопления квадратов модулей независимых преобразований.
- [`audio\dsp\spgramcf_set_freq`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2602) — Задать центральную частоту принятого сигнала.
- [`audio\dsp\spgramcf_set_rate`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2603) — Задать частоту отсчётов принятого сигнала.
- [`audio\dsp\spgramcf_write`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2604) — Записать блок отсчётов в объект, выполняя внутреннее преобразование по необходимости.
- [`audio\dsp\spgramf_clear`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2605) — Сбросить внутреннее состояние, сохранив внутренний буфер.
- [`audio\dsp\spgramf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2606) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\spgramf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2607) — Создать периодограмму с полным набором параметров.
- [`audio\dsp\spgramf_create_default`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2608) — Создать периодограмму с заданным размером преобразования, окном Kaiser–Bessel длины `_nfft/2` и шагом `_nfft/4`.
- [`audio\dsp\spgramf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2609) — Удалить периодограмму и освободить всю внутреннюю память.
- [`audio\dsp\spgramf_estimate_psd`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2610) — Оценить спектр входного сигнала с помощью временного объекта.
- [`audio\dsp\spgramf_export_gnuplot`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2611) — Выгрузить самостоятельный файл gnuplot со спектром; вернуть `0` при успехе, ненулевое значение при ошибке.
- [`audio\dsp\spgramf_get_alpha`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2612) — Получить ширину полосы фильтра накопления квадратов модулей независимых преобразований.
- [`audio\dsp\spgramf_get_delay`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2613) — Получить интервал между преобразованиями.
- [`audio\dsp\spgramf_get_nfft`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2614) — Получить размер преобразования FFT.
- [`audio\dsp\spgramf_get_num_samples`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2615) — Получить число отсчётов, обработанных после сброса.
- [`audio\dsp\spgramf_get_num_samples_total`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2616) — Получить число отсчётов, обработанных с момента создания объекта.
- [`audio\dsp\spgramf_get_num_transforms`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2617) — Получить число преобразований после сброса.
- [`audio\dsp\spgramf_get_num_transforms_total`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2618) — Получить число преобразований с момента создания объекта.
- [`audio\dsp\spgramf_get_psd`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2619) — Вычислить периодограмму текущего буфера со сдвигом FFT и значениями в децибелах.
- [`audio\dsp\spgramf_get_psd_mag`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2620) — Вычислить периодограмму текущего буфера со сдвигом FFT и линейными значениями.
- [`audio\dsp\spgramf_get_window_len`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2621) — Получить длину входного окна сглаживания.
- [`audio\dsp\spgramf_get_wtype`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2622) — Получить тип окна оценки спектра.
- [`audio\dsp\spgramf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2623) — Вывести внутреннее состояние объекта в `stdout`.
- [`audio\dsp\spgramf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2624) — Добавить один отсчёт в объект, выполнив внутреннее преобразование при необходимости.
- [`audio\dsp\spgramf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2625) — Полностью вернуть объект в исходное состояние.
- [`audio\dsp\spgramf_set_alpha`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2626) — Задать ширину полосы фильтра накопления квадратов модулей независимых преобразований.
- [`audio\dsp\spgramf_set_freq`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2627) — Задать центральную частоту принятого сигнала.
- [`audio\dsp\spgramf_set_rate`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2628) — Задать частоту отсчётов принятого сигнала.
- [`audio\dsp\spgramf_write`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2629) — Записать блок отсчётов в объект, выполняя внутреннее преобразование по необходимости.
- [`audio\dsp\spwaterfallcf_clear`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2630) — Сбросить внутреннее состояние, сохранив внутренний буфер.
- [`audio\dsp\spwaterfallcf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2631) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\spwaterfallcf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2632) — Создать спектральную диаграмму с полным набором параметров.
- [`audio\dsp\spwaterfallcf_create_default`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2633) — Создать спектральную диаграмму с окном Kaiser–Bessel и параметрами по умолчанию.
- [`audio\dsp\spwaterfallcf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2634) — Удалить спектральную диаграмму и освободить всю внутреннюю память.
- [`audio\dsp\spwaterfallcf_export`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2635) — Выгрузить набор файлов для построения графиков.
- [`audio\dsp\spwaterfallcf_get_delay`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2636) — Получить интервал между преобразованиями оценки спектра.
- [`audio\dsp\spwaterfallcf_get_num_freq`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2637) — Получить размер FFT — число столбцов спектральной плотности мощности.
- [`audio\dsp\spwaterfallcf_get_num_samples_total`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2638) — Получить число отсчётов, обработанных с момента создания объекта.
- [`audio\dsp\spwaterfallcf_get_num_time`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2639) — Получить число накопленных FFT — число строк спектральной плотности мощности.
- [`audio\dsp\spwaterfallcf_get_psd`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2640) — Получить спектральную плотность мощности размера `nfft × time`.
- [`audio\dsp\spwaterfallcf_get_window_len`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2641) — Получить длину окна оценки спектра.
- [`audio\dsp\spwaterfallcf_get_wtype`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2642) — Получить тип окна оценки спектра.
- [`audio\dsp\spwaterfallcf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2643) — Вывести внутреннее состояние объекта в `stdout`.
- [`audio\dsp\spwaterfallcf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2644) — Добавить один отсчёт в объект, выполнив внутреннее преобразование при необходимости.
- [`audio\dsp\spwaterfallcf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2645) — Полностью вернуть объект в исходное состояние.
- [`audio\dsp\spwaterfallcf_set_commands`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2646) — Задать команды, выполняемые непосредственно перед `plot`.
- [`audio\dsp\spwaterfallcf_set_dims`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2647) — Задать размер области рисования.
- [`audio\dsp\spwaterfallcf_set_freq`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2648) — Задать центральную частоту принятого сигнала.
- [`audio\dsp\spwaterfallcf_set_rate`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2649) — Задать частоту отсчётов принятого сигнала.
- [`audio\dsp\spwaterfallcf_write`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2650) — Записать блок отсчётов в объект, выполняя внутреннее преобразование по необходимости.
- [`audio\dsp\spwaterfallf_clear`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2651) — Сбросить внутреннее состояние, сохранив внутренний буфер.
- [`audio\dsp\spwaterfallf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2652) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\spwaterfallf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2653) — Создать спектральную диаграмму с полным набором параметров.
- [`audio\dsp\spwaterfallf_create_default`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2654) — Создать спектральную диаграмму с окном Kaiser–Bessel и параметрами по умолчанию.
- [`audio\dsp\spwaterfallf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2655) — Удалить спектральную диаграмму и освободить всю внутреннюю память.
- [`audio\dsp\spwaterfallf_export`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2656) — Выгрузить набор файлов для построения графиков.
- [`audio\dsp\spwaterfallf_get_delay`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2657) — Получить интервал между преобразованиями оценки спектра.
- [`audio\dsp\spwaterfallf_get_num_freq`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2658) — Получить размер FFT — число столбцов спектральной плотности мощности.
- [`audio\dsp\spwaterfallf_get_num_samples_total`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2659) — Получить число отсчётов, обработанных с момента создания объекта.
- [`audio\dsp\spwaterfallf_get_num_time`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2660) — Получить число накопленных FFT — число строк спектральной плотности мощности.
- [`audio\dsp\spwaterfallf_get_psd`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2661) — Получить спектральную плотность мощности размера `nfft × time`.
- [`audio\dsp\spwaterfallf_get_window_len`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2662) — Получить длину окна оценки спектра.
- [`audio\dsp\spwaterfallf_get_wtype`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2663) — Получить тип окна оценки спектра.
- [`audio\dsp\spwaterfallf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2664) — Вывести внутреннее состояние объекта в `stdout`.
- [`audio\dsp\spwaterfallf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2665) — Добавить один отсчёт в объект, выполнив внутреннее преобразование при необходимости.
- [`audio\dsp\spwaterfallf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2666) — Полностью вернуть объект в исходное состояние.
- [`audio\dsp\spwaterfallf_set_commands`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2667) — Задать команды, выполняемые непосредственно перед `plot`.
- [`audio\dsp\spwaterfallf_set_dims`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2668) — Задать размер области рисования.
- [`audio\dsp\spwaterfallf_set_freq`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2669) — Задать центральную частоту принятого сигнала.
- [`audio\dsp\spwaterfallf_set_rate`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2670) — Задать частоту отсчётов принятого сигнала.
- [`audio\dsp\spwaterfallf_write`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2671) — Записать блок отсчётов в объект, выполняя внутреннее преобразование по необходимости.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
