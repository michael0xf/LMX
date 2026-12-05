# Преобразования сигналов

Преобразования сигналов — библиотеки KISS FFT, PFFFT и wavelib.

[Все группы операторов](../operators.ru.md)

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

- `math\transform\fft_init`
- `math\transform\fft_real_init`
- `math\transform\kfc_fft`
- `math\transform\kfc_ifft`
- `math\transform\kiss_fft`
- `math\transform\kiss_fft_alloc`
- `math\transform\kiss_fft_cleanup`
- `math\transform\kiss_fft_next_fast_size`
- `math\transform\kiss_fft_stride`
- `math\transform\kiss_fftnd`
- `math\transform\kiss_fftnd_alloc`
- `math\transform\kiss_fftndr`
- `math\transform\kiss_fftndr_alloc`
- `math\transform\kiss_fftndri`
- `math\transform\kiss_fftr`
- `math\transform\kiss_fftr_alloc`
- `math\transform\kiss_fftri`
- `math\transform\pffastconv_apply`
- `math\transform\pffastconv_destroy_setup`
- `math\transform\pffastconv_free`
- `math\transform\pffastconv_malloc`
- `math\transform\pffastconv_new_setup`
- `math\transform\pffastconv_simd_size`
- `math\transform\pffft_aligned_free`
- `math\transform\pffft_aligned_malloc`
- `math\transform\pffft_destroy_setup`
- `math\transform\pffft_is_power_of_two`
- `math\transform\pffft_is_valid_size`
- `math\transform\pffft_min_fft_size`
- `math\transform\pffft_nearest_transform_size`
- `math\transform\pffft_new_setup`
- `math\transform\pffft_next_power_of_two`
- `math\transform\pffft_simd_arch`
- `math\transform\pffft_simd_size`
- `math\transform\pffft_transform`
- `math\transform\pffft_transform_ordered`
- `math\transform\pffft_zconvert_zp`
- `math\transform\pffft_zconvolve`
- `math\transform\pffft_zconvolve_accumulate`
- `math\transform\pffft_zconvolve_no_accu`
- `math\transform\pffft_zconvolve_scale`
- `math\transform\pffft_zconvolve_zp`
- `math\transform\pffft_zreorder`
- `math\transform\pffftd_aligned_free`
- `math\transform\pffftd_aligned_malloc`
- `math\transform\pffftd_destroy_setup`
- `math\transform\pffftd_is_power_of_two`
- `math\transform\pffftd_is_valid_size`
- `math\transform\pffftd_min_fft_size`
- `math\transform\pffftd_nearest_transform_size`
- `math\transform\pffftd_new_setup`
- `math\transform\pffftd_next_power_of_two`
- `math\transform\pffftd_simd_arch`
- `math\transform\pffftd_simd_size`
- `math\transform\pffftd_transform`
- `math\transform\pffftd_transform_ordered`
- `math\transform\pffftd_zconvert_zp`
- `math\transform\pffftd_zconvolve`
- `math\transform\pffftd_zconvolve_accumulate`
- `math\transform\pffftd_zconvolve_no_accu`
- `math\transform\pffftd_zconvolve_scale`
- `math\transform\pffftd_zconvolve_zp`
- `math\transform\pffftd_zreorder`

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

- `math\transform\cwt`
- `math\transform\cwt_free`
- `math\transform\cwt_init`
- `math\transform\cwt_summary`
- `math\transform\dwt`
- `math\transform\dwt2`
- `math\transform\getCWTScaleLength`
- `math\transform\getDWTRecCoeff`
- `math\transform\icwt`
- `math\transform\idwt`
- `math\transform\idwt2`
- `math\transform\imodwt`
- `math\transform\imodwt2`
- `math\transform\modwt`
- `math\transform\modwt2`
- `math\transform\modwtshrink`
- `math\transform\setCWTPadding`
- `math\transform\setCWTScaleVector`
- `math\transform\setCWTScales`
- `math\transform\setDWT2Extension`
- `math\transform\setDWTExtension`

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

- `math\transform\conv_init`
- `math\transform\denoise`
- `math\transform\denoise_free`
- `math\transform\denoise_init`
- `math\transform\dispWT2Coeffs`
- `math\transform\dwpt`
- `math\transform\getDWPTCoeffs`
- `math\transform\getDWPTNodelength`
- `math\transform\getDWTmra`
- `math\transform\getMODWTmra`
- `math\transform\getSWTmra`
- `math\transform\getWT2Coeffs`
- `math\transform\getWTREECoeffs`
- `math\transform\getWTREENodelength`
- `math\transform\idwpt`
- `math\transform\iswt`
- `math\transform\iswt2`
- `math\transform\kfc_cleanup`
- `math\transform\mad`
- `math\transform\setDWPTEntropy`
- `math\transform\setDWPTExtension`
- `math\transform\setDenoiseMethod`
- `math\transform\setDenoiseParameters`
- `math\transform\setDenoiseWTExtension`
- `math\transform\setDenoiseWTMethod`
- `math\transform\setWTConv`
- `math\transform\setWTREEExtension`
- `math\transform\sureshrink`
- `math\transform\swt`
- `math\transform\swt2`
- `math\transform\visushrink`
- `math\transform\wave_free`
- `math\transform\wave_init`
- `math\transform\wave_summary`
- `math\transform\wpt_free`
- `math\transform\wpt_init`
- `math\transform\wpt_summary`
- `math\transform\wt2_free`
- `math\transform\wt2_init`
- `math\transform\wt2_summary`
- `math\transform\wt_free`
- `math\transform\wt_init`
- `math\transform\wt_summary`
- `math\transform\wtree`
- `math\transform\wtree_free`
- `math\transform\wtree_init`
- `math\transform\wtree_summary`

[Все группы операторов](../operators.ru.md)
