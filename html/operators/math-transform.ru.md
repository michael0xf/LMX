# Преобразования сигналов

Преобразования сигналов — библиотеки KISS FFT, PFFFT и wavelib.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\transform`.

Перед преобразованием задайте длину, направление и вещественный или комплексный формат. Повторные преобразования одного размера используют подготовленный план. Wavelet-преобразования дополнительно выбирают wavelet и уровни разложения.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| KISS FFT | [Справка](../../docs/core_catalog/bindings/base_kissfft.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L53088) | Компактное FFT со смешанными основаниями. |
| wavelib | [Справка](../../docs/core_catalog/bindings/base_wavelib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L54210) | Дискретные, пакетные и непрерывные вейвлет-преобразования. |
| PFFFT | [Справка](../../docs/core_catalog/bindings/numeric_extra_pffft.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L53377) | FFT одинарной и двойной точности с выровненными буферами и ограничениями размера для конкретного преобразования. |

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

- [`math\transform\fft_init`](../../docs/core_catalog/bindings/math.lm2#L55584)
- [`math\transform\fft_real_init`](../../docs/core_catalog/bindings/math.lm2#L55585)
- [`math\transform\kfc_fft`](../../docs/core_catalog/bindings/math.lm2#L55605)
- [`math\transform\kfc_ifft`](../../docs/core_catalog/bindings/math.lm2#L55606)
- [`math\transform\kiss_fft`](../../docs/core_catalog/bindings/math.lm2#L55607)
- [`math\transform\kiss_fft_alloc`](../../docs/core_catalog/bindings/math.lm2#L55608)
- [`math\transform\kiss_fft_cleanup`](../../docs/core_catalog/bindings/math.lm2#L55609)
- [`math\transform\kiss_fft_next_fast_size`](../../docs/core_catalog/bindings/math.lm2#L55610)
- [`math\transform\kiss_fft_stride`](../../docs/core_catalog/bindings/math.lm2#L55611)
- [`math\transform\kiss_fftnd`](../../docs/core_catalog/bindings/math.lm2#L55612)
- [`math\transform\kiss_fftnd_alloc`](../../docs/core_catalog/bindings/math.lm2#L55613)
- [`math\transform\kiss_fftndr`](../../docs/core_catalog/bindings/math.lm2#L55614)
- [`math\transform\kiss_fftndr_alloc`](../../docs/core_catalog/bindings/math.lm2#L55615)
- [`math\transform\kiss_fftndri`](../../docs/core_catalog/bindings/math.lm2#L55616)
- [`math\transform\kiss_fftr`](../../docs/core_catalog/bindings/math.lm2#L55617)
- [`math\transform\kiss_fftr_alloc`](../../docs/core_catalog/bindings/math.lm2#L55618)
- [`math\transform\kiss_fftri`](../../docs/core_catalog/bindings/math.lm2#L55619)
- [`math\transform\pffastconv_apply`](../../docs/core_catalog/bindings/math.lm2#L55624)
- [`math\transform\pffastconv_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L55625)
- [`math\transform\pffastconv_free`](../../docs/core_catalog/bindings/math.lm2#L55626)
- [`math\transform\pffastconv_malloc`](../../docs/core_catalog/bindings/math.lm2#L55627)
- [`math\transform\pffastconv_new_setup`](../../docs/core_catalog/bindings/math.lm2#L55628)
- [`math\transform\pffastconv_simd_size`](../../docs/core_catalog/bindings/math.lm2#L55629)
- [`math\transform\pffft_aligned_free`](../../docs/core_catalog/bindings/math.lm2#L55630)
- [`math\transform\pffft_aligned_malloc`](../../docs/core_catalog/bindings/math.lm2#L55631)
- [`math\transform\pffft_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L55632)
- [`math\transform\pffft_is_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L55633)
- [`math\transform\pffft_is_valid_size`](../../docs/core_catalog/bindings/math.lm2#L55634)
- [`math\transform\pffft_min_fft_size`](../../docs/core_catalog/bindings/math.lm2#L55635)
- [`math\transform\pffft_nearest_transform_size`](../../docs/core_catalog/bindings/math.lm2#L55636)
- [`math\transform\pffft_new_setup`](../../docs/core_catalog/bindings/math.lm2#L55637)
- [`math\transform\pffft_next_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L55638)
- [`math\transform\pffft_simd_arch`](../../docs/core_catalog/bindings/math.lm2#L55639)
- [`math\transform\pffft_simd_size`](../../docs/core_catalog/bindings/math.lm2#L55640)
- [`math\transform\pffft_transform`](../../docs/core_catalog/bindings/math.lm2#L55641)
- [`math\transform\pffft_transform_ordered`](../../docs/core_catalog/bindings/math.lm2#L55642)
- [`math\transform\pffft_zconvert_zp`](../../docs/core_catalog/bindings/math.lm2#L55643)
- [`math\transform\pffft_zconvolve`](../../docs/core_catalog/bindings/math.lm2#L55644)
- [`math\transform\pffft_zconvolve_accumulate`](../../docs/core_catalog/bindings/math.lm2#L55645)
- [`math\transform\pffft_zconvolve_no_accu`](../../docs/core_catalog/bindings/math.lm2#L55646)
- [`math\transform\pffft_zconvolve_scale`](../../docs/core_catalog/bindings/math.lm2#L55647)
- [`math\transform\pffft_zconvolve_zp`](../../docs/core_catalog/bindings/math.lm2#L55648)
- [`math\transform\pffft_zreorder`](../../docs/core_catalog/bindings/math.lm2#L55649)
- [`math\transform\pffftd_aligned_free`](../../docs/core_catalog/bindings/math.lm2#L55650)
- [`math\transform\pffftd_aligned_malloc`](../../docs/core_catalog/bindings/math.lm2#L55651)
- [`math\transform\pffftd_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L55652)
- [`math\transform\pffftd_is_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L55653)
- [`math\transform\pffftd_is_valid_size`](../../docs/core_catalog/bindings/math.lm2#L55654)
- [`math\transform\pffftd_min_fft_size`](../../docs/core_catalog/bindings/math.lm2#L55655)
- [`math\transform\pffftd_nearest_transform_size`](../../docs/core_catalog/bindings/math.lm2#L55656)
- [`math\transform\pffftd_new_setup`](../../docs/core_catalog/bindings/math.lm2#L55657)
- [`math\transform\pffftd_next_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L55658)
- [`math\transform\pffftd_simd_arch`](../../docs/core_catalog/bindings/math.lm2#L55659)
- [`math\transform\pffftd_simd_size`](../../docs/core_catalog/bindings/math.lm2#L55660)
- [`math\transform\pffftd_transform`](../../docs/core_catalog/bindings/math.lm2#L55661)
- [`math\transform\pffftd_transform_ordered`](../../docs/core_catalog/bindings/math.lm2#L55662)
- [`math\transform\pffftd_zconvert_zp`](../../docs/core_catalog/bindings/math.lm2#L55663)
- [`math\transform\pffftd_zconvolve`](../../docs/core_catalog/bindings/math.lm2#L55664)
- [`math\transform\pffftd_zconvolve_accumulate`](../../docs/core_catalog/bindings/math.lm2#L55665)
- [`math\transform\pffftd_zconvolve_no_accu`](../../docs/core_catalog/bindings/math.lm2#L55666)
- [`math\transform\pffftd_zconvolve_scale`](../../docs/core_catalog/bindings/math.lm2#L55667)
- [`math\transform\pffftd_zconvolve_zp`](../../docs/core_catalog/bindings/math.lm2#L55668)
- [`math\transform\pffftd_zreorder`](../../docs/core_catalog/bindings/math.lm2#L55669)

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

- [`math\transform\cwt`](../../docs/core_catalog/bindings/math.lm2#L55573)
- [`math\transform\cwt_free`](../../docs/core_catalog/bindings/math.lm2#L55574)
- [`math\transform\cwt_init`](../../docs/core_catalog/bindings/math.lm2#L55575)
- [`math\transform\cwt_summary`](../../docs/core_catalog/bindings/math.lm2#L55576)
- [`math\transform\dwt`](../../docs/core_catalog/bindings/math.lm2#L55582)
- [`math\transform\dwt2`](../../docs/core_catalog/bindings/math.lm2#L55583)
- [`math\transform\getCWTScaleLength`](../../docs/core_catalog/bindings/math.lm2#L55586)
- [`math\transform\getDWTRecCoeff`](../../docs/core_catalog/bindings/math.lm2#L55589)
- [`math\transform\icwt`](../../docs/core_catalog/bindings/math.lm2#L55596)
- [`math\transform\idwt`](../../docs/core_catalog/bindings/math.lm2#L55598)
- [`math\transform\idwt2`](../../docs/core_catalog/bindings/math.lm2#L55599)
- [`math\transform\imodwt`](../../docs/core_catalog/bindings/math.lm2#L55600)
- [`math\transform\imodwt2`](../../docs/core_catalog/bindings/math.lm2#L55601)
- [`math\transform\modwt`](../../docs/core_catalog/bindings/math.lm2#L55621)
- [`math\transform\modwt2`](../../docs/core_catalog/bindings/math.lm2#L55622)
- [`math\transform\modwtshrink`](../../docs/core_catalog/bindings/math.lm2#L55623)
- [`math\transform\setCWTPadding`](../../docs/core_catalog/bindings/math.lm2#L55670)
- [`math\transform\setCWTScaleVector`](../../docs/core_catalog/bindings/math.lm2#L55671)
- [`math\transform\setCWTScales`](../../docs/core_catalog/bindings/math.lm2#L55672)
- [`math\transform\setDWT2Extension`](../../docs/core_catalog/bindings/math.lm2#L55675)
- [`math\transform\setDWTExtension`](../../docs/core_catalog/bindings/math.lm2#L55676)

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

- [`math\transform\conv_init`](../../docs/core_catalog/bindings/math.lm2#L55572)
- [`math\transform\denoise`](../../docs/core_catalog/bindings/math.lm2#L55577)
- [`math\transform\denoise_free`](../../docs/core_catalog/bindings/math.lm2#L55578)
- [`math\transform\denoise_init`](../../docs/core_catalog/bindings/math.lm2#L55579)
- [`math\transform\dispWT2Coeffs`](../../docs/core_catalog/bindings/math.lm2#L55580)
- [`math\transform\dwpt`](../../docs/core_catalog/bindings/math.lm2#L55581)
- [`math\transform\getDWPTCoeffs`](../../docs/core_catalog/bindings/math.lm2#L55587)
- [`math\transform\getDWPTNodelength`](../../docs/core_catalog/bindings/math.lm2#L55588)
- [`math\transform\getDWTmra`](../../docs/core_catalog/bindings/math.lm2#L55590)
- [`math\transform\getMODWTmra`](../../docs/core_catalog/bindings/math.lm2#L55591)
- [`math\transform\getSWTmra`](../../docs/core_catalog/bindings/math.lm2#L55592)
- [`math\transform\getWT2Coeffs`](../../docs/core_catalog/bindings/math.lm2#L55593)
- [`math\transform\getWTREECoeffs`](../../docs/core_catalog/bindings/math.lm2#L55594)
- [`math\transform\getWTREENodelength`](../../docs/core_catalog/bindings/math.lm2#L55595)
- [`math\transform\idwpt`](../../docs/core_catalog/bindings/math.lm2#L55597)
- [`math\transform\iswt`](../../docs/core_catalog/bindings/math.lm2#L55602)
- [`math\transform\iswt2`](../../docs/core_catalog/bindings/math.lm2#L55603)
- [`math\transform\kfc_cleanup`](../../docs/core_catalog/bindings/math.lm2#L55604)
- [`math\transform\mad`](../../docs/core_catalog/bindings/math.lm2#L55620)
- [`math\transform\setDWPTEntropy`](../../docs/core_catalog/bindings/math.lm2#L55673)
- [`math\transform\setDWPTExtension`](../../docs/core_catalog/bindings/math.lm2#L55674)
- [`math\transform\setDenoiseMethod`](../../docs/core_catalog/bindings/math.lm2#L55677)
- [`math\transform\setDenoiseParameters`](../../docs/core_catalog/bindings/math.lm2#L55678)
- [`math\transform\setDenoiseWTExtension`](../../docs/core_catalog/bindings/math.lm2#L55679)
- [`math\transform\setDenoiseWTMethod`](../../docs/core_catalog/bindings/math.lm2#L55680)
- [`math\transform\setWTConv`](../../docs/core_catalog/bindings/math.lm2#L55681)
- [`math\transform\setWTREEExtension`](../../docs/core_catalog/bindings/math.lm2#L55682)
- [`math\transform\sureshrink`](../../docs/core_catalog/bindings/math.lm2#L55683)
- [`math\transform\swt`](../../docs/core_catalog/bindings/math.lm2#L55684)
- [`math\transform\swt2`](../../docs/core_catalog/bindings/math.lm2#L55685)
- [`math\transform\visushrink`](../../docs/core_catalog/bindings/math.lm2#L55686)
- [`math\transform\wave_free`](../../docs/core_catalog/bindings/math.lm2#L55687)
- [`math\transform\wave_init`](../../docs/core_catalog/bindings/math.lm2#L55688)
- [`math\transform\wave_summary`](../../docs/core_catalog/bindings/math.lm2#L55689)
- [`math\transform\wpt_free`](../../docs/core_catalog/bindings/math.lm2#L55690)
- [`math\transform\wpt_init`](../../docs/core_catalog/bindings/math.lm2#L55691)
- [`math\transform\wpt_summary`](../../docs/core_catalog/bindings/math.lm2#L55692)
- [`math\transform\wt2_free`](../../docs/core_catalog/bindings/math.lm2#L55693)
- [`math\transform\wt2_init`](../../docs/core_catalog/bindings/math.lm2#L55694)
- [`math\transform\wt2_summary`](../../docs/core_catalog/bindings/math.lm2#L55695)
- [`math\transform\wt_free`](../../docs/core_catalog/bindings/math.lm2#L55696)
- [`math\transform\wt_init`](../../docs/core_catalog/bindings/math.lm2#L55697)
- [`math\transform\wt_summary`](../../docs/core_catalog/bindings/math.lm2#L55698)
- [`math\transform\wtree`](../../docs/core_catalog/bindings/math.lm2#L55699)
- [`math\transform\wtree_free`](../../docs/core_catalog/bindings/math.lm2#L55700)
- [`math\transform\wtree_init`](../../docs/core_catalog/bindings/math.lm2#L55701)
- [`math\transform\wtree_summary`](../../docs/core_catalog/bindings/math.lm2#L55702)

[Все группы операторов](../operators.ru.md)
