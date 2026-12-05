# Преобразования сигналов

Преобразования сигналов — библиотеки KISS FFT, PFFFT и wavelib.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\transform`.

Перед преобразованием задайте длину, направление и вещественный или комплексный формат. Повторные преобразования одного размера используют подготовленный план. Wavelet-преобразования дополнительно выбирают wavelet и уровни разложения.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| KISS FFT | [Справка](../../docs/core_catalog/bindings/base_kissfft.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_kissfft.lm3) | Компактное FFT со смешанными основаниями. |
| wavelib | [Справка](../../docs/core_catalog/bindings/base_wavelib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_wavelib.lm3) | Дискретные, пакетные и непрерывные вейвлет-преобразования. |
| PFFFT | [Справка](../../docs/core_catalog/bindings/numeric_extra_pffft.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3) | FFT одинарной и двойной точности с выровненными буферами и ограничениями размера для конкретного преобразования. |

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

- [`math\transform\fft_init`](../../docs/core_catalog/bindings/base_wavelib.lm3#L791)
- [`math\transform\fft_real_init`](../../docs/core_catalog/bindings/base_wavelib.lm3#L804)
- [`math\transform\kfc_fft`](../../docs/core_catalog/bindings/base_kissfft.lm3#L148)
- [`math\transform\kfc_ifft`](../../docs/core_catalog/bindings/base_kissfft.lm3#L162)
- [`math\transform\kiss_fft`](../../docs/core_catalog/bindings/base_kissfft.lm3#L176)
- [`math\transform\kiss_fft_alloc`](../../docs/core_catalog/bindings/base_kissfft.lm3#L190)
- [`math\transform\kiss_fft_cleanup`](../../docs/core_catalog/bindings/base_kissfft.lm3#L133)
- [`math\transform\kiss_fft_next_fast_size`](../../docs/core_catalog/bindings/base_kissfft.lm3#L138)
- [`math\transform\kiss_fft_stride`](../../docs/core_catalog/bindings/base_kissfft.lm3#L205)
- [`math\transform\kiss_fftnd`](../../docs/core_catalog/bindings/base_kissfft.lm3#L220)
- [`math\transform\kiss_fftnd_alloc`](../../docs/core_catalog/bindings/base_kissfft.lm3#L234)
- [`math\transform\kiss_fftndr`](../../docs/core_catalog/bindings/base_kissfft.lm3#L250)
- [`math\transform\kiss_fftndr_alloc`](../../docs/core_catalog/bindings/base_kissfft.lm3#L264)
- [`math\transform\kiss_fftndri`](../../docs/core_catalog/bindings/base_kissfft.lm3#L280)
- [`math\transform\kiss_fftr`](../../docs/core_catalog/bindings/base_kissfft.lm3#L294)
- [`math\transform\kiss_fftr_alloc`](../../docs/core_catalog/bindings/base_kissfft.lm3#L308)
- [`math\transform\kiss_fftri`](../../docs/core_catalog/bindings/base_kissfft.lm3#L323)
- [`math\transform\pffastconv_apply`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L422)
- [`math\transform\pffastconv_destroy_setup`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L438)
- [`math\transform\pffastconv_free`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L450)
- [`math\transform\pffastconv_malloc`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L462)
- [`math\transform\pffastconv_new_setup`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L474)
- [`math\transform\pffastconv_simd_size`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L489)
- [`math\transform\pffft_aligned_free`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L500)
- [`math\transform\pffft_aligned_malloc`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L512)
- [`math\transform\pffft_destroy_setup`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L524)
- [`math\transform\pffft_is_power_of_two`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L536)
- [`math\transform\pffft_is_valid_size`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L548)
- [`math\transform\pffft_min_fft_size`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L561)
- [`math\transform\pffft_nearest_transform_size`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L573)
- [`math\transform\pffft_new_setup`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L587)
- [`math\transform\pffft_next_power_of_two`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L600)
- [`math\transform\pffft_simd_arch`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L612)
- [`math\transform\pffft_simd_size`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L398)
- [`math\transform\pffft_transform`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L623)
- [`math\transform\pffft_transform_ordered`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L639)
- [`math\transform\pffft_zconvert_zp`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L655)
- [`math\transform\pffft_zconvolve`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L670)
- [`math\transform\pffft_zconvolve_accumulate`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L685)
- [`math\transform\pffft_zconvolve_no_accu`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L701)
- [`math\transform\pffft_zconvolve_scale`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L717)
- [`math\transform\pffft_zconvolve_zp`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L733)
- [`math\transform\pffft_zreorder`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L748)
- [`math\transform\pffftd_aligned_free`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L763)
- [`math\transform\pffftd_aligned_malloc`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L775)
- [`math\transform\pffftd_destroy_setup`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L787)
- [`math\transform\pffftd_is_power_of_two`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L404)
- [`math\transform\pffftd_is_valid_size`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L799)
- [`math\transform\pffftd_min_fft_size`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L812)
- [`math\transform\pffftd_nearest_transform_size`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L824)
- [`math\transform\pffftd_new_setup`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L838)
- [`math\transform\pffftd_next_power_of_two`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L412)
- [`math\transform\pffftd_simd_arch`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L851)
- [`math\transform\pffftd_simd_size`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L862)
- [`math\transform\pffftd_transform`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L873)
- [`math\transform\pffftd_transform_ordered`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L889)
- [`math\transform\pffftd_zconvert_zp`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L905)
- [`math\transform\pffftd_zconvolve`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L920)
- [`math\transform\pffftd_zconvolve_accumulate`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L935)
- [`math\transform\pffftd_zconvolve_no_accu`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L951)
- [`math\transform\pffftd_zconvolve_scale`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L967)
- [`math\transform\pffftd_zconvolve_zp`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L983)
- [`math\transform\pffftd_zreorder`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L998)

<a id="example-capi_4488a19c73e22051"></a>
### Пример: `math\transform\kiss_fft_next_fast_size`

Округление длины преобразования вверх до числа с простыми множителями 2, 3 и 5.

```lmx
Examples:
    usage:
        int: n 17
        return: int
        run:
            return: C99Direct_capi_4488a19c73e22051\invoke(n := n)
```

В CODE этот пример можно вызвать с конкретными аргументами:

```lmx
C99Help_base_kissfft\Examples\usage\run(17)
C99Help_base_kissfft\Examples\usage\run(30)
```

Результаты по порядку: `18`, `30`.


В проверке примера ожидается: `18`.

[Пример на LMX](../../docs/core_catalog/bindings/base_kissfft.help.lmx#L39) · [Тест на LMX](../../docs/core_catalog/bindings/base_kissfft.help.lmx#L53)


<a id="example-capi_59749e9a3e6b7a49"></a>
### Пример: `math\transform\pffft_next_power_of_two`

Округление требуемой рабочей длины 17 вверх до следующей степени двух.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_numeric_extra_pffft\capi_59749e9a3e6b7a49(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_N` | `17` — Положительная длина входа, заведомо помещающаяся в диапазон знакового `int`. |

Условия примера:

- Вспомогательная функция только округляет до степени двух. Перед созданием преобразования дополнительно проверьте минимальную длину и факторизацию, поддерживаемые выбранным вещественным или комплексным преобразованием.

В проверке примера ожидается: `32`.

[Пример на LMX](../../docs/core_catalog/bindings/numeric_extra_pffft.help.lmx#L45) · [Тест на LMX](../../docs/core_catalog/bindings/numeric_extra_pffft.help.lmx#L62)


<a id="purpose-wavelets"></a>
## Wavelet-преобразования

| Аргументы | Назначение и использование |
| --- | --- |
| `wt`, `object` | Подготовленный объект wavelet-преобразования с параметрами разложения. |
| `inp`, `oup`, `wavecoeff` | Входной сигнал, выход восстановленного сигнала и коэффициенты разложения. |
| `siglength`, `N`, `J` | Число отсчётов сигнала и число уровней разложения. |
| `ext`, `extension`, `dwtop` | Способ продолжения границ и вариант вычисления DWT. |
| `dt`, `s0`, `dj` | Шаг исходного сигнала, начальный масштаб и шаг по масштабам CWT. |

- [`math\transform\cwt`](../../docs/core_catalog/bindings/base_wavelib.lm3#L645)
- [`math\transform\cwt_free`](../../docs/core_catalog/bindings/base_wavelib.lm3#L658)
- [`math\transform\cwt_init`](../../docs/core_catalog/bindings/base_wavelib.lm3#L670)
- [`math\transform\cwt_summary`](../../docs/core_catalog/bindings/base_wavelib.lm3#L686)
- [`math\transform\dwt`](../../docs/core_catalog/bindings/base_wavelib.lm3#L765)
- [`math\transform\dwt2`](../../docs/core_catalog/bindings/base_wavelib.lm3#L778)
- [`math\transform\getCWTScaleLength`](../../docs/core_catalog/bindings/base_wavelib.lm3#L622)
- [`math\transform\getDWTRecCoeff`](../../docs/core_catalog/bindings/base_wavelib.lm3#L846)
- [`math\transform\icwt`](../../docs/core_catalog/bindings/base_wavelib.lm3#L953)
- [`math\transform\idwt`](../../docs/core_catalog/bindings/base_wavelib.lm3#L979)
- [`math\transform\idwt2`](../../docs/core_catalog/bindings/base_wavelib.lm3#L992)
- [`math\transform\imodwt`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1006)
- [`math\transform\imodwt2`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1019)
- [`math\transform\modwt`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1073)
- [`math\transform\modwt2`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1086)
- [`math\transform\modwtshrink`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1099)
- [`math\transform\setCWTPadding`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1118)
- [`math\transform\setCWTScaleVector`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1131)
- [`math\transform\setCWTScales`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1147)
- [`math\transform\setDWT2Extension`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1190)
- [`math\transform\setDWTExtension`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1203)

<a id="example-capi_083f8084ae837c48"></a>
### Пример: `math\transform\getCWTScaleLength`

Вычисление стандартного числа масштабов CWT для восьми входных отсчётов.

```lmx
Examples:
    usage:
        int: N 8
        return: int
        run:
            return: C99Direct_capi_083f8084ae837c48\invoke(N := N)
```

В CODE этот пример можно вызвать с конкретными аргументами:

```lmx
C99Help_base_wavelib\Examples\usage\run(8)
```

Результаты по порядку: `4`.


В проверке примера ожидается: `4`.

[Пример на LMX](../../docs/core_catalog/bindings/base_wavelib.help.lmx#L39) · [Тест на LMX](../../docs/core_catalog/bindings/base_wavelib.help.lmx#L53)


<a id="purpose-plans"></a>
## Планы, размеры и рабочая память

План и рабочие буферы создаются для выбранного размера и формата. Проверка допустимой длины и выбор следующего подходящего размера предшествуют выделению памяти.

| Аргументы | Назначение и использование |
| --- | --- |
| `wt`, `obj`, `object` | Объект плана, настройки которого читаются/меняются или память освобождается. |
| `wname`, `wave`, `method`, `extension`, `J`, `siglength`, `N` | Wavelet, метод, продолжение границ, уровни разложения и длина сигнала. |
| `inp`, `signal`, `X`, `Y`, `wavecoeffs`, `coeffs`, `rows` | Сигнал или матрица входных данных и коэффициенты; `rows` задаёт число строк двумерного случая. |
| `denoised`, `thresh`, `level` | Выходной сигнал после удаления шума, способ порога и выбранный уровень. |

- [`math\transform\conv_init`](../../docs/core_catalog/bindings/base_wavelib.lm3#L632)
- [`math\transform\denoise`](../../docs/core_catalog/bindings/base_wavelib.lm3#L698)
- [`math\transform\denoise_free`](../../docs/core_catalog/bindings/base_wavelib.lm3#L712)
- [`math\transform\denoise_init`](../../docs/core_catalog/bindings/base_wavelib.lm3#L724)
- [`math\transform\dispWT2Coeffs`](../../docs/core_catalog/bindings/base_wavelib.lm3#L738)
- [`math\transform\dwpt`](../../docs/core_catalog/bindings/base_wavelib.lm3#L752)
- [`math\transform\getDWPTCoeffs`](../../docs/core_catalog/bindings/base_wavelib.lm3#L817)
- [`math\transform\getDWPTNodelength`](../../docs/core_catalog/bindings/base_wavelib.lm3#L833)
- [`math\transform\getDWTmra`](../../docs/core_catalog/bindings/base_wavelib.lm3#L868)
- [`math\transform\getMODWTmra`](../../docs/core_catalog/bindings/base_wavelib.lm3#L881)
- [`math\transform\getSWTmra`](../../docs/core_catalog/bindings/base_wavelib.lm3#L894)
- [`math\transform\getWT2Coeffs`](../../docs/core_catalog/bindings/base_wavelib.lm3#L907)
- [`math\transform\getWTREECoeffs`](../../docs/core_catalog/bindings/base_wavelib.lm3#L924)
- [`math\transform\getWTREENodelength`](../../docs/core_catalog/bindings/base_wavelib.lm3#L940)
- [`math\transform\idwpt`](../../docs/core_catalog/bindings/base_wavelib.lm3#L966)
- [`math\transform\iswt`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1033)
- [`math\transform\iswt2`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1046)
- [`math\transform\kfc_cleanup`](../../docs/core_catalog/bindings/base_kissfft.lm3#L128)
- [`math\transform\mad`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1060)
- [`math\transform\setDWPTEntropy`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1163)
- [`math\transform\setDWPTExtension`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1177)
- [`math\transform\setDenoiseMethod`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1216)
- [`math\transform\setDenoiseParameters`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1229)
- [`math\transform\setDenoiseWTExtension`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1243)
- [`math\transform\setDenoiseWTMethod`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1256)
- [`math\transform\setWTConv`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1269)
- [`math\transform\setWTREEExtension`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1282)
- [`math\transform\sureshrink`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1295)
- [`math\transform\swt`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1315)
- [`math\transform\swt2`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1328)
- [`math\transform\visushrink`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1341)
- [`math\transform\wave_free`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1361)
- [`math\transform\wave_init`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1373)
- [`math\transform\wave_summary`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1385)
- [`math\transform\wpt_free`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1397)
- [`math\transform\wpt_init`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1409)
- [`math\transform\wpt_summary`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1423)
- [`math\transform\wt2_free`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1435)
- [`math\transform\wt2_init`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1447)
- [`math\transform\wt2_summary`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1463)
- [`math\transform\wt_free`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1475)
- [`math\transform\wt_init`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1487)
- [`math\transform\wt_summary`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1502)
- [`math\transform\wtree`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1514)
- [`math\transform\wtree_free`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1527)
- [`math\transform\wtree_init`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1539)
- [`math\transform\wtree_summary`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1553)

[Все группы операторов](../operators.ru.md)
