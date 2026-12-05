# Преобразования сигналов

Преобразования сигналов — библиотеки KISS FFT, PFFFT и wavelib.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\transform`.

Перед преобразованием задайте длину, направление и вещественный или комплексный формат. Повторные преобразования одного размера используют подготовленный план. Wavelet-преобразования дополнительно выбирают wavelet и уровни разложения.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| KISS FFT | [Справка](../../docs/core_catalog/bindings/base_kissfft.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L47029) | Компактное FFT со смешанными основаниями. |
| wavelib | [Справка](../../docs/core_catalog/bindings/base_wavelib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L48033) | Дискретные, пакетные и непрерывные вейвлет-преобразования. |
| PFFFT | [Справка](../../docs/core_catalog/bindings/numeric_extra_pffft.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L47289) | FFT одинарной и двойной точности с выровненными буферами и ограничениями размера для конкретного преобразования. |

## Содержание

- [Преобразование Fourier](#purpose-fft)
- [Wavelet-преобразования](#purpose-wavelets)
- [Планы, размеры и рабочая память](#purpose-plans)

<a id="purpose-fft"></a>
## Преобразование Fourier

Порядок спектральных коэффициентов и нормировка входят в контракт преобразования. У PFFFT обратное преобразование прямого даёт `N × input`; для восстановления исходного масштаба применяется множитель `1/N`.

| Аргументы | Назначение и использование |
| --- | --- |
| `setup`, `cfg` | План FFT, подготовленный для нужной длины и real/complex-формата. |
| `N`, `nfft` | Длина преобразования в отсчётах. |
| `input`, `output`, `fin`, `fout`, `timedata`, `freqdata` | Входной/выходной массивы; real FFT длины N использует N вещественных отсчётов и соответствующее упакованное частотное представление. |
| `direction`, `inverse_fft` | Направление преобразования. PFFFT не нормирует результат: forward с последующим backward даёт N×input. |
| `dft_a`, `dft_b`, `dft_ab`, `scaling` | Спектры двух сигналов, место для спектра их свёртки и коэффициент масштаба. |
| `mem`, `lenmem` | Готовая память плана и её размер в байтах; запрос размера позволяет подготовить её заранее. |

- [`math\transform\fft_init`](../../docs/core_catalog/bindings/math.lm2#L48051)
- [`math\transform\fft_real_init`](../../docs/core_catalog/bindings/math.lm2#L48056)
- [`math\transform\kfc_fft`](../../docs/core_catalog/bindings/math.lm2#L47056)
- [`math\transform\kfc_ifft`](../../docs/core_catalog/bindings/math.lm2#L47061)
- [`math\transform\kiss_fft`](../../docs/core_catalog/bindings/math.lm2#L47124)
- [`math\transform\kiss_fft_alloc`](../../docs/core_catalog/bindings/math.lm2#L47038)
- [`math\transform\kiss_fft_cleanup`](../../docs/core_catalog/bindings/math.lm2#L47166)
- [`math\transform\kiss_fft_next_fast_size`](../../docs/core_catalog/bindings/math.lm2#L47159)
- [`math\transform\kiss_fft_stride`](../../docs/core_catalog/bindings/math.lm2#L47093)
- [`math\transform\kiss_fftnd`](../../docs/core_catalog/bindings/math.lm2#L47129)
- [`math\transform\kiss_fftnd_alloc`](../../docs/core_catalog/bindings/math.lm2#L47144)
- [`math\transform\kiss_fftndr`](../../docs/core_catalog/bindings/math.lm2#L47074)
- [`math\transform\kiss_fftndr_alloc`](../../docs/core_catalog/bindings/math.lm2#L47149)
- [`math\transform\kiss_fftndri`](../../docs/core_catalog/bindings/math.lm2#L47106)
- [`math\transform\kiss_fftr`](../../docs/core_catalog/bindings/math.lm2#L47079)
- [`math\transform\kiss_fftr_alloc`](../../docs/core_catalog/bindings/math.lm2#L47043)
- [`math\transform\kiss_fftri`](../../docs/core_catalog/bindings/math.lm2#L47111)
- [`math\transform\pffastconv_apply`](../../docs/core_catalog/bindings/math.lm2#L47380)
- [`math\transform\pffastconv_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L47559)
- [`math\transform\pffastconv_free`](../../docs/core_catalog/bindings/math.lm2#L47564)
- [`math\transform\pffastconv_malloc`](../../docs/core_catalog/bindings/math.lm2#L47631)
- [`math\transform\pffastconv_new_setup`](../../docs/core_catalog/bindings/math.lm2#L47365)
- [`math\transform\pffastconv_simd_size`](../../docs/core_catalog/bindings/math.lm2#L47517)
- [`math\transform\pffft_aligned_free`](../../docs/core_catalog/bindings/math.lm2#L47569)
- [`math\transform\pffft_aligned_malloc`](../../docs/core_catalog/bindings/math.lm2#L47636)
- [`math\transform\pffft_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L47574)
- [`math\transform\pffft_is_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L47295)
- [`math\transform\pffft_is_valid_size`](../../docs/core_catalog/bindings/math.lm2#L47312)
- [`math\transform\pffft_min_fft_size`](../../docs/core_catalog/bindings/math.lm2#L47543)
- [`math\transform\pffft_nearest_transform_size`](../../docs/core_catalog/bindings/math.lm2#L47346)
- [`math\transform\pffft_new_setup`](../../docs/core_catalog/bindings/math.lm2#L47328)
- [`math\transform\pffft_next_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L47300)
- [`math\transform\pffft_simd_arch`](../../docs/core_catalog/bindings/math.lm2#L47522)
- [`math\transform\pffft_simd_size`](../../docs/core_catalog/bindings/math.lm2#L47659)
- [`math\transform\pffft_transform`](../../docs/core_catalog/bindings/math.lm2#L47442)
- [`math\transform\pffft_transform_ordered`](../../docs/core_catalog/bindings/math.lm2#L47447)
- [`math\transform\pffft_zconvert_zp`](../../docs/core_catalog/bindings/math.lm2#L47408)
- [`math\transform\pffft_zconvolve`](../../docs/core_catalog/bindings/math.lm2#L47597)
- [`math\transform\pffft_zconvolve_accumulate`](../../docs/core_catalog/bindings/math.lm2#L47497)
- [`math\transform\pffft_zconvolve_no_accu`](../../docs/core_catalog/bindings/math.lm2#L47502)
- [`math\transform\pffft_zconvolve_scale`](../../docs/core_catalog/bindings/math.lm2#L47507)
- [`math\transform\pffft_zconvolve_zp`](../../docs/core_catalog/bindings/math.lm2#L47615)
- [`math\transform\pffft_zreorder`](../../docs/core_catalog/bindings/math.lm2#L47422)
- [`math\transform\pffftd_aligned_free`](../../docs/core_catalog/bindings/math.lm2#L47579)
- [`math\transform\pffftd_aligned_malloc`](../../docs/core_catalog/bindings/math.lm2#L47641)
- [`math\transform\pffftd_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L47584)
- [`math\transform\pffftd_is_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L47651)
- [`math\transform\pffftd_is_valid_size`](../../docs/core_catalog/bindings/math.lm2#L47317)
- [`math\transform\pffftd_min_fft_size`](../../docs/core_catalog/bindings/math.lm2#L47548)
- [`math\transform\pffftd_nearest_transform_size`](../../docs/core_catalog/bindings/math.lm2#L47351)
- [`math\transform\pffftd_new_setup`](../../docs/core_catalog/bindings/math.lm2#L47333)
- [`math\transform\pffftd_next_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L47653)
- [`math\transform\pffftd_simd_arch`](../../docs/core_catalog/bindings/math.lm2#L47527)
- [`math\transform\pffftd_simd_size`](../../docs/core_catalog/bindings/math.lm2#L47532)
- [`math\transform\pffftd_transform`](../../docs/core_catalog/bindings/math.lm2#L47452)
- [`math\transform\pffftd_transform_ordered`](../../docs/core_catalog/bindings/math.lm2#L47457)
- [`math\transform\pffftd_zconvert_zp`](../../docs/core_catalog/bindings/math.lm2#L47394)
- [`math\transform\pffftd_zconvolve`](../../docs/core_catalog/bindings/math.lm2#L47602)
- [`math\transform\pffftd_zconvolve_accumulate`](../../docs/core_catalog/bindings/math.lm2#L47472)
- [`math\transform\pffftd_zconvolve_no_accu`](../../docs/core_catalog/bindings/math.lm2#L47477)
- [`math\transform\pffftd_zconvolve_scale`](../../docs/core_catalog/bindings/math.lm2#L47482)
- [`math\transform\pffftd_zconvolve_zp`](../../docs/core_catalog/bindings/math.lm2#L47620)
- [`math\transform\pffftd_zreorder`](../../docs/core_catalog/bindings/math.lm2#L47427)

<a id="example-capi_4488a19c73e22051"></a>
### Пример: `math\transform\kiss_fft_next_fast_size`

Округление длины преобразования вверх до числа с простыми множителями 2, 3 и 5.

```lmx
Examples:
    usage:
        int: n 17
        return: int
        run:
            return: math\transform\kiss_fft_next_fast_size(n := n)
```

В CODE этот пример можно вызвать с конкретными аргументами:

```lmx
C99Help_base_kissfft\Examples\usage\run(17)
C99Help_base_kissfft\Examples\usage\run(30)
```

Результаты по порядку: `18`, `30`.


В проверке примера ожидается: `18`.

[Пример на LMX](../../docs/core_catalog/bindings/base_kissfft.help.lmx#L41) · [Тест на LMX](../../docs/core_catalog/bindings/base_kissfft.help.lmx#L55)


<a id="example-capi_59749e9a3e6b7a49"></a>
### Пример: `math\transform\pffft_next_power_of_two`

Округление требуемой рабочей длины 17 вверх до следующей степени двух.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: math\transform\pffft\prepared\pffft_next_power_of_two(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_N` | `17` — Положительная длина входа, заведомо помещающаяся в диапазон знакового `int`. |

Условия примера:

- Вспомогательная функция только округляет до степени двух. Перед созданием преобразования дополнительно проверьте минимальную длину и факторизацию, поддерживаемые выбранным вещественным или комплексным преобразованием.

В проверке примера ожидается: `32`.

[Пример на LMX](../../docs/core_catalog/bindings/numeric_extra_pffft.help.lmx#L47) · [Тест на LMX](../../docs/core_catalog/bindings/numeric_extra_pffft.help.lmx#L63)


<a id="purpose-wavelets"></a>
## Wavelet-преобразования

| Аргументы | Назначение и использование |
| --- | --- |
| `wt`, `object` | Подготовленный объект wavelet-преобразования с параметрами разложения. |
| `inp`, `oup`, `wavecoeff` | Входной сигнал, выход восстановленного сигнала и коэффициенты разложения. |
| `siglength`, `N`, `J` | Число отсчётов сигнала и число уровней разложения. |
| `ext`, `extension`, `dwtop` | Способ продолжения границ и вариант вычисления DWT. |
| `dt`, `s0`, `dj` | Шаг исходного сигнала, начальный масштаб и шаг по масштабам CWT. |

- [`math\transform\cwt`](../../docs/core_catalog/bindings/math.lm2#L48264)
- [`math\transform\cwt_free`](../../docs/core_catalog/bindings/math.lm2#L48587)
- [`math\transform\cwt_init`](../../docs/core_catalog/bindings/math.lm2#L48478)
- [`math\transform\cwt_summary`](../../docs/core_catalog/bindings/math.lm2#L48622)
- [`math\transform\dwt`](../../docs/core_catalog/bindings/math.lm2#L48274)
- [`math\transform\dwt2`](../../docs/core_catalog/bindings/math.lm2#L48279)
- [`math\transform\getCWTScaleLength`](../../docs/core_catalog/bindings/math.lm2#L48668)
- [`math\transform\getDWTRecCoeff`](../../docs/core_catalog/bindings/math.lm2#L48566)
- [`math\transform\icwt`](../../docs/core_catalog/bindings/math.lm2#L48206)
- [`math\transform\idwt`](../../docs/core_catalog/bindings/math.lm2#L48222)
- [`math\transform\idwt2`](../../docs/core_catalog/bindings/math.lm2#L48446)
- [`math\transform\imodwt`](../../docs/core_catalog/bindings/math.lm2#L48227)
- [`math\transform\imodwt2`](../../docs/core_catalog/bindings/math.lm2#L48451)
- [`math\transform\modwt`](../../docs/core_catalog/bindings/math.lm2#L48284)
- [`math\transform\modwt2`](../../docs/core_catalog/bindings/math.lm2#L48289)
- [`math\transform\modwtshrink`](../../docs/core_catalog/bindings/math.lm2#L48521)
- [`math\transform\setCWTPadding`](../../docs/core_catalog/bindings/math.lm2#L48112)
- [`math\transform\setCWTScaleVector`](../../docs/core_catalog/bindings/math.lm2#L48364)
- [`math\transform\setCWTScales`](../../docs/core_catalog/bindings/math.lm2#L48084)
- [`math\transform\setDWT2Extension`](../../docs/core_catalog/bindings/math.lm2#L48243)
- [`math\transform\setDWTExtension`](../../docs/core_catalog/bindings/math.lm2#L48248)

<a id="example-capi_083f8084ae837c48"></a>
### Пример: `math\transform\getCWTScaleLength`

Вычисление стандартного числа масштабов CWT для восьми входных отсчётов.

```lmx
Examples:
    usage:
        int: N 8
        return: int
        run:
            return: math\transform\getCWTScaleLength(N := N)
```

В CODE этот пример можно вызвать с конкретными аргументами:

```lmx
C99Help_base_wavelib\Examples\usage\run(8)
```

Результаты по порядку: `4`.


В проверке примера ожидается: `4`.

[Пример на LMX](../../docs/core_catalog/bindings/base_wavelib.help.lmx#L41) · [Тест на LMX](../../docs/core_catalog/bindings/base_wavelib.help.lmx#L55)


<a id="purpose-plans"></a>
## Планы, размеры и рабочая память

План и рабочие буферы создаются для выбранного размера и формата. Проверка допустимой длины и выбор следующего подходящего размера предшествуют выделению памяти.

| Аргументы | Назначение и использование |
| --- | --- |
| `wt`, `obj`, `object` | Объект плана, настройки которого читаются/меняются или память освобождается. |
| `wname`, `wave`, `method`, `extension`, `J`, `siglength`, `N` | Wavelet, метод, продолжение границ, уровни разложения и длина сигнала. |
| `inp`, `signal`, `X`, `Y`, `wavecoeffs`, `coeffs`, `rows` | Сигнал или матрица входных данных и коэффициенты; `rows` задаёт число строк двумерного случая. |
| `denoised`, `thresh`, `level` | Выходной сигнал после удаления шума, способ порога и выбранный уровень. |

- [`math\transform\conv_init`](../../docs/core_catalog/bindings/math.lm2#L48040)
- [`math\transform\denoise`](../../docs/core_catalog/bindings/math.lm2#L48422)
- [`math\transform\denoise_free`](../../docs/core_catalog/bindings/math.lm2#L48592)
- [`math\transform\denoise_init`](../../docs/core_catalog/bindings/math.lm2#L48069)
- [`math\transform\dispWT2Coeffs`](../../docs/core_catalog/bindings/math.lm2#L48503)
- [`math\transform\dwpt`](../../docs/core_catalog/bindings/math.lm2#L48269)
- [`math\transform\getDWPTCoeffs`](../../docs/core_catalog/bindings/math.lm2#L48145)
- [`math\transform\getDWPTNodelength`](../../docs/core_catalog/bindings/math.lm2#L48096)
- [`math\transform\getDWTmra`](../../docs/core_catalog/bindings/math.lm2#L48326)
- [`math\transform\getMODWTmra`](../../docs/core_catalog/bindings/math.lm2#L48331)
- [`math\transform\getSWTmra`](../../docs/core_catalog/bindings/math.lm2#L48336)
- [`math\transform\getWT2Coeffs`](../../docs/core_catalog/bindings/math.lm2#L48409)
- [`math\transform\getWTREECoeffs`](../../docs/core_catalog/bindings/math.lm2#L48150)
- [`math\transform\getWTREENodelength`](../../docs/core_catalog/bindings/math.lm2#L48101)
- [`math\transform\idwpt`](../../docs/core_catalog/bindings/math.lm2#L48217)
- [`math\transform\iswt`](../../docs/core_catalog/bindings/math.lm2#L48315)
- [`math\transform\iswt2`](../../docs/core_catalog/bindings/math.lm2#L48463)
- [`math\transform\kfc_cleanup`](../../docs/core_catalog/bindings/math.lm2#L47164)
- [`math\transform\mad`](../../docs/core_catalog/bindings/math.lm2#L48490)
- [`math\transform\setDWPTEntropy`](../../docs/core_catalog/bindings/math.lm2#L48349)
- [`math\transform\setDWPTExtension`](../../docs/core_catalog/bindings/math.lm2#L48238)
- [`math\transform\setDenoiseMethod`](../../docs/core_catalog/bindings/math.lm2#L48162)
- [`math\transform\setDenoiseParameters`](../../docs/core_catalog/bindings/math.lm2#L48434)
- [`math\transform\setDenoiseWTExtension`](../../docs/core_catalog/bindings/math.lm2#L48173)
- [`math\transform\setDenoiseWTMethod`](../../docs/core_catalog/bindings/math.lm2#L48184)
- [`math\transform\setWTConv`](../../docs/core_catalog/bindings/math.lm2#L48195)
- [`math\transform\setWTREEExtension`](../../docs/core_catalog/bindings/math.lm2#L48253)
- [`math\transform\sureshrink`](../../docs/core_catalog/bindings/math.lm2#L48540)
- [`math\transform\swt`](../../docs/core_catalog/bindings/math.lm2#L48294)
- [`math\transform\swt2`](../../docs/core_catalog/bindings/math.lm2#L48299)
- [`math\transform\visushrink`](../../docs/core_catalog/bindings/math.lm2#L48545)
- [`math\transform\wave_free`](../../docs/core_catalog/bindings/math.lm2#L48597)
- [`math\transform\wave_init`](../../docs/core_catalog/bindings/math.lm2#L48658)
- [`math\transform\wave_summary`](../../docs/core_catalog/bindings/math.lm2#L48577)
- [`math\transform\wpt_free`](../../docs/core_catalog/bindings/math.lm2#L48602)
- [`math\transform\wpt_init`](../../docs/core_catalog/bindings/math.lm2#L48125)
- [`math\transform\wpt_summary`](../../docs/core_catalog/bindings/math.lm2#L48627)
- [`math\transform\wt2_free`](../../docs/core_catalog/bindings/math.lm2#L48632)
- [`math\transform\wt2_init`](../../docs/core_catalog/bindings/math.lm2#L48393)
- [`math\transform\wt2_summary`](../../docs/core_catalog/bindings/math.lm2#L48637)
- [`math\transform\wt_free`](../../docs/core_catalog/bindings/math.lm2#L48607)
- [`math\transform\wt_init`](../../docs/core_catalog/bindings/math.lm2#L48378)
- [`math\transform\wt_summary`](../../docs/core_catalog/bindings/math.lm2#L48642)
- [`math\transform\wtree`](../../docs/core_catalog/bindings/math.lm2#L48304)
- [`math\transform\wtree_free`](../../docs/core_catalog/bindings/math.lm2#L48612)
- [`math\transform\wtree_init`](../../docs/core_catalog/bindings/math.lm2#L48130)
- [`math\transform\wtree_summary`](../../docs/core_catalog/bindings/math.lm2#L48647)

[Все группы операторов](../operators.ru.md)
