# Преобразования сигналов

Преобразования сигналов — библиотеки KISS FFT, PFFFT и wavelib.

[Все группы операторов](../operators.ru.md)

Группа: `math\transform`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| KISS FFT | [Справка](../../docs/core_catalog/bindings/base_kissfft.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_kissfft.lm3) | [Каталог](../../docs/core_catalog/catalog/base_kissfft.lmx) |
| wavelib | [Справка](../../docs/core_catalog/bindings/base_wavelib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_wavelib.lm3) | [Каталог](../../docs/core_catalog/catalog/base_wavelib.lmx) |
| PFFFT | [Справка](../../docs/core_catalog/bindings/numeric_extra_pffft.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3) | [Каталог](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx) |

## Содержание

- [Преобразование Fourier](#purpose-fft)
- [Wavelet-преобразования](#purpose-wavelets)
- [Планы, размеры и рабочая память](#purpose-plans)

<a id="purpose-fft"></a>
## Преобразование Fourier

- [`math\transform\fft_init`](../../docs/core_catalog/catalog/base_wavelib.lmx#L58)
- [`math\transform\fft_real_init`](../../docs/core_catalog/catalog/base_wavelib.lmx#L59)
- [`math\transform\kfc_fft`](../../docs/core_catalog/catalog/base_kissfft.lmx#L46)
- [`math\transform\kfc_ifft`](../../docs/core_catalog/catalog/base_kissfft.lmx#L47)
- [`math\transform\kiss_fft`](../../docs/core_catalog/catalog/base_kissfft.lmx#L48)
- [`math\transform\kiss_fft_alloc`](../../docs/core_catalog/catalog/base_kissfft.lmx#L49)
- [`math\transform\kiss_fft_cleanup`](../../docs/core_catalog/catalog/base_kissfft.lmx#L50)
- [`math\transform\kiss_fft_next_fast_size`](../../docs/core_catalog/catalog/base_kissfft.lmx#L51)
- [`math\transform\kiss_fft_stride`](../../docs/core_catalog/catalog/base_kissfft.lmx#L52)
- [`math\transform\kiss_fftnd`](../../docs/core_catalog/catalog/base_kissfft.lmx#L53)
- [`math\transform\kiss_fftnd_alloc`](../../docs/core_catalog/catalog/base_kissfft.lmx#L54)
- [`math\transform\kiss_fftndr`](../../docs/core_catalog/catalog/base_kissfft.lmx#L55)
- [`math\transform\kiss_fftndr_alloc`](../../docs/core_catalog/catalog/base_kissfft.lmx#L56)
- [`math\transform\kiss_fftndri`](../../docs/core_catalog/catalog/base_kissfft.lmx#L57)
- [`math\transform\kiss_fftr`](../../docs/core_catalog/catalog/base_kissfft.lmx#L58)
- [`math\transform\kiss_fftr_alloc`](../../docs/core_catalog/catalog/base_kissfft.lmx#L59)
- [`math\transform\kiss_fftri`](../../docs/core_catalog/catalog/base_kissfft.lmx#L61)
- [`math\transform\pffastconv_apply`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L44)
- [`math\transform\pffastconv_destroy_setup`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L45)
- [`math\transform\pffastconv_free`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L46)
- [`math\transform\pffastconv_malloc`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L47)
- [`math\transform\pffastconv_new_setup`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L48)
- [`math\transform\pffastconv_simd_size`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L49)
- [`math\transform\pffft_aligned_free`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L50)
- [`math\transform\pffft_aligned_malloc`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L51)
- [`math\transform\pffft_destroy_setup`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L52)
- [`math\transform\pffft_is_power_of_two`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L53)
- [`math\transform\pffft_is_valid_size`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L54)
- [`math\transform\pffft_min_fft_size`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L55)
- [`math\transform\pffft_nearest_transform_size`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L56)
- [`math\transform\pffft_new_setup`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L57)
- [`math\transform\pffft_next_power_of_two`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L58)
- [`math\transform\pffft_simd_arch`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L59)
- [`math\transform\pffft_simd_size`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L60)
- [`math\transform\pffft_transform`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L61)
- [`math\transform\pffft_transform_ordered`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L62)
- [`math\transform\pffft_zconvert_zp`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L63)
- [`math\transform\pffft_zconvolve`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L64)
- [`math\transform\pffft_zconvolve_accumulate`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L65)
- [`math\transform\pffft_zconvolve_no_accu`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L66)
- [`math\transform\pffft_zconvolve_scale`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L67)
- [`math\transform\pffft_zconvolve_zp`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L68)
- [`math\transform\pffft_zreorder`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L69)
- [`math\transform\pffftd_aligned_free`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L70)
- [`math\transform\pffftd_aligned_malloc`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L71)
- [`math\transform\pffftd_destroy_setup`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L72)
- [`math\transform\pffftd_is_power_of_two`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L73)
- [`math\transform\pffftd_is_valid_size`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L74)
- [`math\transform\pffftd_min_fft_size`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L75)
- [`math\transform\pffftd_nearest_transform_size`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L76)
- [`math\transform\pffftd_new_setup`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L77)
- [`math\transform\pffftd_next_power_of_two`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L78)
- [`math\transform\pffftd_simd_arch`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L79)
- [`math\transform\pffftd_simd_size`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L80)
- [`math\transform\pffftd_transform`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L81)
- [`math\transform\pffftd_transform_ordered`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L82)
- [`math\transform\pffftd_zconvert_zp`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L83)
- [`math\transform\pffftd_zconvolve`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L84)
- [`math\transform\pffftd_zconvolve_accumulate`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L85)
- [`math\transform\pffftd_zconvolve_no_accu`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L86)
- [`math\transform\pffftd_zconvolve_scale`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L87)
- [`math\transform\pffftd_zconvolve_zp`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L88)
- [`math\transform\pffftd_zreorder`](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx#L89)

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

В проверке примера ожидается: `18`.

[Пример и проверка результата](../../docs/core_catalog/bindings/base_kissfft.help.lmx)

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

[Пример и проверка результата](../../docs/core_catalog/bindings/numeric_extra_pffft.help.lmx)

<a id="purpose-wavelets"></a>
## Wavelet-преобразования

- [`math\transform\cwt`](../../docs/core_catalog/catalog/base_wavelib.lmx#L47)
- [`math\transform\cwt_free`](../../docs/core_catalog/catalog/base_wavelib.lmx#L48)
- [`math\transform\cwt_init`](../../docs/core_catalog/catalog/base_wavelib.lmx#L49)
- [`math\transform\cwt_summary`](../../docs/core_catalog/catalog/base_wavelib.lmx#L50)
- [`math\transform\dwt`](../../docs/core_catalog/catalog/base_wavelib.lmx#L56)
- [`math\transform\dwt2`](../../docs/core_catalog/catalog/base_wavelib.lmx#L57)
- [`math\transform\getCWTScaleLength`](../../docs/core_catalog/catalog/base_wavelib.lmx#L60)
- [`math\transform\getDWTRecCoeff`](../../docs/core_catalog/catalog/base_wavelib.lmx#L63)
- [`math\transform\icwt`](../../docs/core_catalog/catalog/base_wavelib.lmx#L70)
- [`math\transform\idwt`](../../docs/core_catalog/catalog/base_wavelib.lmx#L72)
- [`math\transform\idwt2`](../../docs/core_catalog/catalog/base_wavelib.lmx#L73)
- [`math\transform\imodwt`](../../docs/core_catalog/catalog/base_wavelib.lmx#L74)
- [`math\transform\imodwt2`](../../docs/core_catalog/catalog/base_wavelib.lmx#L75)
- [`math\transform\modwt`](../../docs/core_catalog/catalog/base_wavelib.lmx#L79)
- [`math\transform\modwt2`](../../docs/core_catalog/catalog/base_wavelib.lmx#L80)
- [`math\transform\modwtshrink`](../../docs/core_catalog/catalog/base_wavelib.lmx#L81)
- [`math\transform\setCWTPadding`](../../docs/core_catalog/catalog/base_wavelib.lmx#L82)
- [`math\transform\setCWTScaleVector`](../../docs/core_catalog/catalog/base_wavelib.lmx#L83)
- [`math\transform\setCWTScales`](../../docs/core_catalog/catalog/base_wavelib.lmx#L84)
- [`math\transform\setDWT2Extension`](../../docs/core_catalog/catalog/base_wavelib.lmx#L87)
- [`math\transform\setDWTExtension`](../../docs/core_catalog/catalog/base_wavelib.lmx#L88)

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

В проверке примера ожидается: `4`.

[Пример и проверка результата](../../docs/core_catalog/bindings/base_wavelib.help.lmx)

<a id="purpose-plans"></a>
## Планы, размеры и рабочая память

- [`math\transform\conv_init`](../../docs/core_catalog/catalog/base_wavelib.lmx#L46)
- [`math\transform\denoise`](../../docs/core_catalog/catalog/base_wavelib.lmx#L51)
- [`math\transform\denoise_free`](../../docs/core_catalog/catalog/base_wavelib.lmx#L52)
- [`math\transform\denoise_init`](../../docs/core_catalog/catalog/base_wavelib.lmx#L53)
- [`math\transform\dispWT2Coeffs`](../../docs/core_catalog/catalog/base_wavelib.lmx#L54)
- [`math\transform\dwpt`](../../docs/core_catalog/catalog/base_wavelib.lmx#L55)
- [`math\transform\getDWPTCoeffs`](../../docs/core_catalog/catalog/base_wavelib.lmx#L61)
- [`math\transform\getDWPTNodelength`](../../docs/core_catalog/catalog/base_wavelib.lmx#L62)
- [`math\transform\getDWTmra`](../../docs/core_catalog/catalog/base_wavelib.lmx#L64)
- [`math\transform\getMODWTmra`](../../docs/core_catalog/catalog/base_wavelib.lmx#L65)
- [`math\transform\getSWTmra`](../../docs/core_catalog/catalog/base_wavelib.lmx#L66)
- [`math\transform\getWT2Coeffs`](../../docs/core_catalog/catalog/base_wavelib.lmx#L67)
- [`math\transform\getWTREECoeffs`](../../docs/core_catalog/catalog/base_wavelib.lmx#L68)
- [`math\transform\getWTREENodelength`](../../docs/core_catalog/catalog/base_wavelib.lmx#L69)
- [`math\transform\idwpt`](../../docs/core_catalog/catalog/base_wavelib.lmx#L71)
- [`math\transform\iswt`](../../docs/core_catalog/catalog/base_wavelib.lmx#L76)
- [`math\transform\iswt2`](../../docs/core_catalog/catalog/base_wavelib.lmx#L77)
- [`math\transform\kfc_cleanup`](../../docs/core_catalog/catalog/base_kissfft.lmx#L45)
- [`math\transform\mad`](../../docs/core_catalog/catalog/base_wavelib.lmx#L78)
- [`math\transform\setDWPTEntropy`](../../docs/core_catalog/catalog/base_wavelib.lmx#L85)
- [`math\transform\setDWPTExtension`](../../docs/core_catalog/catalog/base_wavelib.lmx#L86)
- [`math\transform\setDenoiseMethod`](../../docs/core_catalog/catalog/base_wavelib.lmx#L89)
- [`math\transform\setDenoiseParameters`](../../docs/core_catalog/catalog/base_wavelib.lmx#L90)
- [`math\transform\setDenoiseWTExtension`](../../docs/core_catalog/catalog/base_wavelib.lmx#L91)
- [`math\transform\setDenoiseWTMethod`](../../docs/core_catalog/catalog/base_wavelib.lmx#L92)
- [`math\transform\setWTConv`](../../docs/core_catalog/catalog/base_wavelib.lmx#L93)
- [`math\transform\setWTREEExtension`](../../docs/core_catalog/catalog/base_wavelib.lmx#L94)
- [`math\transform\sureshrink`](../../docs/core_catalog/catalog/base_wavelib.lmx#L95)
- [`math\transform\swt`](../../docs/core_catalog/catalog/base_wavelib.lmx#L96)
- [`math\transform\swt2`](../../docs/core_catalog/catalog/base_wavelib.lmx#L97)
- [`math\transform\visushrink`](../../docs/core_catalog/catalog/base_wavelib.lmx#L98)
- [`math\transform\wave_free`](../../docs/core_catalog/catalog/base_wavelib.lmx#L99)
- [`math\transform\wave_init`](../../docs/core_catalog/catalog/base_wavelib.lmx#L100)
- [`math\transform\wave_summary`](../../docs/core_catalog/catalog/base_wavelib.lmx#L101)
- [`math\transform\wpt_free`](../../docs/core_catalog/catalog/base_wavelib.lmx#L102)
- [`math\transform\wpt_init`](../../docs/core_catalog/catalog/base_wavelib.lmx#L103)
- [`math\transform\wpt_summary`](../../docs/core_catalog/catalog/base_wavelib.lmx#L104)
- [`math\transform\wt2_free`](../../docs/core_catalog/catalog/base_wavelib.lmx#L105)
- [`math\transform\wt2_init`](../../docs/core_catalog/catalog/base_wavelib.lmx#L106)
- [`math\transform\wt2_summary`](../../docs/core_catalog/catalog/base_wavelib.lmx#L107)
- [`math\transform\wt_free`](../../docs/core_catalog/catalog/base_wavelib.lmx#L108)
- [`math\transform\wt_init`](../../docs/core_catalog/catalog/base_wavelib.lmx#L109)
- [`math\transform\wt_summary`](../../docs/core_catalog/catalog/base_wavelib.lmx#L110)
- [`math\transform\wtree`](../../docs/core_catalog/catalog/base_wavelib.lmx#L111)
- [`math\transform\wtree_free`](../../docs/core_catalog/catalog/base_wavelib.lmx#L112)
- [`math\transform\wtree_init`](../../docs/core_catalog/catalog/base_wavelib.lmx#L113)
- [`math\transform\wtree_summary`](../../docs/core_catalog/catalog/base_wavelib.lmx#L114)

[Все группы операторов](../operators.ru.md)
