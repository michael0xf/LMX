# Преобразования сигналов

[Все группы операторов](../operators.ru.md)

Группа: `math\transform`.

## Библиотеки

- [kissfft](#library-base-kissfft)
- [wavelib](#library-base-wavelib)
- [pffft](#library-numeric-extra-pffft)

<a id="library-base-kissfft"></a>
## kissfft

Компактное FFT со смешанными основаниями. Конфигурация создаётся для нужных размера, направления и скалярного типа сборки.

[Справка библиотеки](../../docs/core_catalog/bindings/base_kissfft.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/base_kissfft.lm3) · [Каталог операций](../../docs/core_catalog/catalog/base_kissfft.lmx)

### Пример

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

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/base_kissfft.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `kissfft/kfc.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\transform\kfc_cleanup`](../../third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L48) | `void KISS_FFT_API kfc_cleanup ( void )` |
| [`math\transform\kfc_fft`](../../third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L43) | `void KISS_FFT_API kfc_fft ( int nfft , const kiss_fft_cpx * fin , kiss_fft_cpx * fout )` |
| [`math\transform\kfc_ifft`](../../third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L45) | `void KISS_FFT_API kfc_ifft ( int nfft , const kiss_fft_cpx * fin , kiss_fft_cpx * fout )` |

#### `kissfft/kiss_fft.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\transform\kiss_fft`](../../third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L129) | kiss\_fft(cfg,in\_out\_buf) `void KISS_FFT_API kiss_fft ( kiss_fft_cfg cfg , const kiss_fft_cpx * fin , kiss_fft_cpx * fout )` |
| [`math\transform\kiss_fft_alloc`](../../third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L117) | `kiss_fft_cfg KISS_FFT_API kiss_fft_alloc ( int nfft , int inverse_fft , void * mem , size_t * lenmem )` |
| [`math\transform\kiss_fft_cleanup`](../../third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L144) | `void KISS_FFT_API kiss_fft_cleanup ( void )` |
| [`math\transform\kiss_fft_next_fast_size`](../../third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L150) | `int KISS_FFT_API kiss_fft_next_fast_size ( int n )` |
| [`math\transform\kiss_fft_stride`](../../third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L134) | `void KISS_FFT_API kiss_fft_stride ( kiss_fft_cfg cfg , const kiss_fft_cpx * fin , kiss_fft_cpx * fout , int fin_stride )` |

#### `kissfft/kiss_fftnd.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\transform\kiss_fftnd`](../../third_party/lmx_c99_compact/vendor/kissfft/kiss_fftnd.h#L21) | `void KISS_FFT_API kiss_fftnd ( kiss_fftnd_cfg cfg , const kiss_fft_cpx * fin , kiss_fft_cpx * fout )` |
| [`math\transform\kiss_fftnd_alloc`](../../third_party/lmx_c99_compact/vendor/kissfft/kiss_fftnd.h#L20) | `kiss_fftnd_cfg KISS_FFT_API kiss_fftnd_alloc ( const int * dims , int ndims , int inverse_fft , void * mem , size_t * lenmem )` |

#### `kissfft/kiss_fftndr.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\transform\kiss_fftndr`](../../third_party/lmx_c99_compact/vendor/kissfft/kiss_fftndr.h#L31) | `void KISS_FFT_API kiss_fftndr ( kiss_fftndr_cfg cfg , const kiss_fft_scalar * timedata , kiss_fft_cpx * freqdata )` |
| [`math\transform\kiss_fftndr_alloc`](../../third_party/lmx_c99_compact/vendor/kissfft/kiss_fftndr.h#L23) | `kiss_fftndr_cfg KISS_FFT_API kiss_fftndr_alloc ( const int * dims , int ndims , int inverse_fft , void * mem , size_t * lenmem )` |
| [`math\transform\kiss_fftndri`](../../third_party/lmx_c99_compact/vendor/kissfft/kiss_fftndr.h#L40) | `void KISS_FFT_API kiss_fftndri ( kiss_fftndr_cfg cfg , const kiss_fft_cpx * freqdata , kiss_fft_scalar * timedata )` |

#### `kissfft/kiss_fftr.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\transform\kiss_fftr`](../../third_party/lmx_c99_compact/vendor/kissfft/kiss_fftr.h#L37) | `void KISS_FFT_API kiss_fftr ( kiss_fftr_cfg cfg , const kiss_fft_scalar * timedata , kiss_fft_cpx * freqdata )` |
| [`math\transform\kiss_fftr_alloc`](../../third_party/lmx_c99_compact/vendor/kissfft/kiss_fftr.h#L29) | `kiss_fftr_cfg KISS_FFT_API kiss_fftr_alloc ( int nfft , int inverse_fft , void * mem , size_t * lenmem )` |
| [`math\transform\kiss_fftri`](../../third_party/lmx_c99_compact/vendor/kissfft/kiss_fftr.h#L43) | `void KISS_FFT_API kiss_fftri ( kiss_fftr_cfg cfg , const kiss_fft_cpx * freqdata , kiss_fft_scalar * timedata )` |

<a id="library-base-wavelib"></a>
## wavelib

Дискретные, пакетные и непрерывные вейвлет-преобразования. Объект преобразования сохраняет выбранный вейвлет, размер и формат результата.

[Справка библиотеки](../../docs/core_catalog/bindings/base_wavelib.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/base_wavelib.lm3) · [Каталог операций](../../docs/core_catalog/catalog/base_wavelib.lmx)

### Пример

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

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/base_wavelib.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `wavelib/header/wauxlib.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\transform\denoise`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wauxlib.h#L37) | `void denoise ( denoise_object obj , double * signal , double * denoised )` |
| [`math\transform\denoise_free`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wauxlib.h#L47) | `void denoise_free ( denoise_object object )` |
| [`math\transform\denoise_init`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wauxlib.h#L15) | `denoise_object denoise_init ( int length , int J , const char * wname )` |
| [`math\transform\getDWTRecCoeff`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wauxlib.h#L49) | `void getDWTRecCoeff ( double * coeff , int * length , const char * ctype , const char * ext , int level , int J , double * lpr , double * hpr , int lf , int siglength , double * reccoeff )` |
| [`math\transform\mad`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wauxlib.h#L52) | `double mad ( double * x , int N )` |
| [`math\transform\modwtshrink`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wauxlib.h#L35) | `void modwtshrink ( double * signal , int N , int J , const char * wname , const char * cmethod , const char * ext , const char * thresh , double * denoised )` |
| [`math\transform\setDenoiseMethod`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wauxlib.h#L39) | `void setDenoiseMethod ( denoise_object obj , const char * dmethod )` |
| [`math\transform\setDenoiseParameters`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wauxlib.h#L45) | `void setDenoiseParameters ( denoise_object obj , const char * thresh , const char * level )` |
| [`math\transform\setDenoiseWTExtension`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wauxlib.h#L43) | `void setDenoiseWTExtension ( denoise_object obj , const char * extension )` |
| [`math\transform\setDenoiseWTMethod`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wauxlib.h#L41) | `void setDenoiseWTMethod ( denoise_object obj , const char * wmethod )` |
| [`math\transform\sureshrink`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wauxlib.h#L33) | `void sureshrink ( double * signal , int N , int J , const char * wname , const char * method , const char * ext , const char * thresh , const char * level , double * denoised )` |
| [`math\transform\visushrink`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wauxlib.h#L31) | `void visushrink ( double * signal , int N , int J , const char * wname , const char * method , const char * ext , const char * thresh , const char * level , double * denoised )` |

#### `wavelib/header/wavelib.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\transform\conv_init`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L74) | `conv_object conv_init ( int N , int L )` |
| [`math\transform\cwt`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L265) | `void cwt ( cwt_object wt , const double * inp )` |
| [`math\transform\cwt_free`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L307) | `void cwt_free ( cwt_object object )` |
| [`math\transform\cwt_init`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L169) | `cwt_object cwt_init ( const char * wave , double param , int siglength , double dt , int J )` |
| [`math\transform\cwt_summary`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L295) | `void cwt_summary ( cwt_object wt )` |
| [`math\transform\dispWT2Coeffs`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L285) | `void dispWT2Coeffs ( double * A , int row , int col )` |
| [`math\transform\dwpt`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L223) | `void dwpt ( wpt_object wt , const double * inp )` |
| [`math\transform\dwt`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L215) | `void dwt ( wt_object wt , const double * inp )` |
| [`math\transform\dwt2`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L271) | `double * dwt2 ( wt2_object wt , double * inp )` |
| [`math\transform\fft_init`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L52) | `fft_object fft_init ( int N , int sgn )` |
| [`math\transform\fft_real_init`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L65) | `fft_real_object fft_real_init ( int N , int sgn )` |
| [`math\transform\getCWTScaleLength`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L269) | `int getCWTScaleLength ( int N )` |
| [`math\transform\getDWPTCoeffs`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L257) | `void getDWPTCoeffs ( wpt_object wt , int X , int Y , double * coeffs , int N )` |
| [`math\transform\getDWPTNodelength`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L255) | `int getDWPTNodelength ( wpt_object wt , int X )` |
| [`math\transform\getDWTmra`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L219) | `double * getDWTmra ( wt_object wt , double * wavecoeffs )` |
| [`math\transform\getMODWTmra`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L237) | `double * getMODWTmra ( wt_object wt , double * wavecoeffs )` |
| [`math\transform\getSWTmra`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L231) | `double * getSWTmra ( wt_object wt , double * wavecoeffs )` |
| [`math\transform\getWT2Coeffs`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L283) | `double * getWT2Coeffs ( wt2_object wt , double * wcoeffs , int level , char * type , int * rows , int * cols )` |
| [`math\transform\getWTREECoeffs`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L253) | `void getWTREECoeffs ( wtree_object wt , int X , int Y , double * coeffs , int N )` |
| [`math\transform\getWTREENodelength`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L251) | `int getWTREENodelength ( wtree_object wt , int X )` |
| [`math\transform\icwt`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L267) | `void icwt ( cwt_object wt , double * cwtop )` |
| [`math\transform\idwpt`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L225) | `void idwpt ( wpt_object wt , double * dwtop )` |
| [`math\transform\idwt`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L217) | `void idwt ( wt_object wt , double * dwtop )` |
| [`math\transform\idwt2`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L273) | `void idwt2 ( wt2_object wt , double * wavecoeff , double * oup )` |
| [`math\transform\imodwt`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L235) | `void imodwt ( wt_object wt , double * dwtop )` |
| [`math\transform\imodwt2`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L281) | `void imodwt2 ( wt2_object wt , double * wavecoeff , double * oup )` |
| [`math\transform\iswt`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L229) | `void iswt ( wt_object wt , double * swtop )` |
| [`math\transform\iswt2`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L277) | `void iswt2 ( wt2_object wt , double * wavecoeffs , double * oup )` |
| [`math\transform\modwt`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L233) | `void modwt ( wt_object wt , const double * inp )` |
| [`math\transform\modwt2`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L279) | `double * modwt2 ( wt2_object wt , double * inp )` |
| [`math\transform\setCWTPadding`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L263) | `void setCWTPadding ( cwt_object wt , int pad )` |
| [`math\transform\setCWTScaleVector`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L261) | `void setCWTScaleVector ( cwt_object wt , const double * scale , int J , double s0 , double dj )` |
| [`math\transform\setCWTScales`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L259) | `void setCWTScales ( cwt_object wt , double s0 , double dj , const char * type , int power )` |
| [`math\transform\setDWPTEntropy`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L247) | `void setDWPTEntropy ( wpt_object wt , const char * entropy , double eparam )` |
| [`math\transform\setDWPTExtension`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L243) | `void setDWPTExtension ( wpt_object wt , const char * extension )` |
| [`math\transform\setDWT2Extension`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L245) | `void setDWT2Extension ( wt2_object wt , const char * extension )` |
| [`math\transform\setDWTExtension`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L239) | `void setDWTExtension ( wt_object wt , const char * extension )` |
| [`math\transform\setWTConv`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L249) | `void setWTConv ( wt_object wt , const char * cmethod )` |
| [`math\transform\setWTREEExtension`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L241) | `void setWTREEExtension ( wtree_object wt , const char * extension )` |
| [`math\transform\swt`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L227) | `void swt ( wt_object wt , const double * inp )` |
| [`math\transform\swt2`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L275) | `double * swt2 ( wt2_object wt , double * inp )` |
| [`math\transform\wave_free`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L299) | `void wave_free ( wave_object object )` |
| [`math\transform\wave_init`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L29) | `wave_object wave_init ( const char * wname )` |
| [`math\transform\wave_summary`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L287) | `void wave_summary ( wave_object obj )` |
| [`math\transform\wpt_free`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L305) | `void wpt_free ( wpt_object object )` |
| [`math\transform\wpt_init`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L139) | `wpt_object wpt_init ( wave_object wave , int siglength , int J )` |
| [`math\transform\wpt_summary`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L293) | `void wpt_summary ( wpt_object wt )` |
| [`math\transform\wt2_free`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L309) | `void wt2_free ( wt2_object wt )` |
| [`math\transform\wt2_init`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L196) | `wt2_object wt2_init ( wave_object wave , const char * method , int rows , int cols , int J )` |
| [`math\transform\wt2_summary`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L297) | `void wt2_summary ( wt2_object wt )` |
| [`math\transform\wt_free`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L301) | `void wt_free ( wt_object object )` |
| [`math\transform\wt_init`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L86) | `wt_object wt_init ( wave_object wave , const char * method , int siglength , int J )` |
| [`math\transform\wt_summary`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L289) | `void wt_summary ( wt_object wt )` |
| [`math\transform\wtree`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L221) | `void wtree ( wtree_object wt , const double * inp )` |
| [`math\transform\wtree_free`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L303) | `void wtree_free ( wtree_object object )` |
| [`math\transform\wtree_init`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L112) | `wtree_object wtree_init ( wave_object wave , int siglength , int J )` |
| [`math\transform\wtree_summary`](../../third_party/lmx_c99_compact/vendor/wavelib/header/wavelib.h#L291) | `void wtree_summary ( wtree_object wt )` |

<a id="library-numeric-extra-pffft"></a>
## pffft

FFT одинарной и двойной точности с выровненными буферами и ограничениями размера для конкретного преобразования.

[Справка библиотеки](../../docs/core_catalog/bindings/numeric_extra_pffft.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3) · [Каталог операций](../../docs/core_catalog/catalog/numeric_extra_pffft.lmx)

### Пример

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
| `arg_N` | `17` — A positive input length well within the signed int range. |

Условия примера:

- This helper only rounds to a power of two. Before constructing a transform, still check the selected real/complex transform's supported minimum length and factorization.

В проверке примера ожидается: `32`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/numeric_extra_pffft.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `pffft/pffastconv.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\transform\pffastconv_apply`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffastconv.h#L174) | `PFFASTCONV_EXPORT int pffastconv_apply ( PFFASTCONV_Setup * s , const float * input , int inputLen , float * output , int applyFlush )` |
| [`math\transform\pffastconv_destroy_setup`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffastconv.h#L147) | `PFFASTCONV_EXPORT void pffastconv_destroy_setup ( PFFASTCONV_Setup * )` |
| [`math\transform\pffastconv_free`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffastconv.h#L177) | `PFFASTCONV_EXPORT void pffastconv_free ( void * )` |
| [`math\transform\pffastconv_malloc`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffastconv.h#L176) | `PFFASTCONV_EXPORT void * pffastconv_malloc ( size_t nb_bytes )` |
| [`math\transform\pffastconv_new_setup`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffastconv.h#L145) | `PFFASTCONV_EXPORT PFFASTCONV_Setup * pffastconv_new_setup ( const float * filterCoeffs , int filterLen , int * blockLen , int flags )` |
| [`math\transform\pffastconv_simd_size`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffastconv.h#L180) | `PFFASTCONV_EXPORT int pffastconv_simd_size ( )` |

#### `pffft/pffft.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\transform\pffft_aligned_free`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft.h#L320) | `PFFFT_EXPORT void pffft_aligned_free ( void * )` |
| [`math\transform\pffft_aligned_malloc`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft.h#L319) | `PFFFT_EXPORT void * pffft_aligned_malloc ( size_t nb_bytes )` |
| [`math\transform\pffft_destroy_setup`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft.h#L135) | `PFFFT_EXPORT void pffft_destroy_setup ( PFFFT_Setup * )` |
| [`math\transform\pffft_is_power_of_two`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft.h#L300) | `PFFFT_EXPORT int pffft_is_power_of_two ( int N )` |
| [`math\transform\pffft_is_valid_size`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft.h#L306) | `PFFFT_EXPORT int pffft_is_valid_size ( int N , pffft_transform_t cplx )` |
| [`math\transform\pffft_min_fft_size`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft.h#L292) | `PFFFT_EXPORT int pffft_min_fft_size ( pffft_transform_t transform )` |
| [`math\transform\pffft_nearest_transform_size`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft.h#L312) | `PFFFT_EXPORT int pffft_nearest_transform_size ( int N , pffft_transform_t cplx , int higher )` |
| [`math\transform\pffft_new_setup`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft.h#L134) | `PFFFT_EXPORT PFFFT_Setup * pffft_new_setup ( int N , pffft_transform_t transform )` |
| [`math\transform\pffft_next_power_of_two`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft.h#L297) | `PFFFT_EXPORT int pffft_next_power_of_two ( int N )` |
| [`math\transform\pffft_simd_arch`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft.h#L286) | `PFFFT_EXPORT const char * pffft_simd_arch ( void )` |
| [`math\transform\pffft_simd_size`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft.h#L283) | `PFFFT_EXPORT int pffft_simd_size ( void )` |
| [`math\transform\pffft_transform`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft.h#L169) | `PFFFT_EXPORT void pffft_transform ( const PFFFT_Setup * setup , const float * input , float * output , float * work , pffft_direction_t direction )` |
| [`math\transform\pffft_transform_ordered`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft.h#L178) | `PFFFT_EXPORT void pffft_transform_ordered ( const PFFFT_Setup * setup , const float * input , float * output , float * work , pffft_direction_t direction )` |
| [`math\transform\pffft_zconvert_zp`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft.h#L261) | `PFFFT_EXPORT int pffft_zconvert_zp ( const PFFFT_Setup * setup , const float * in , float * out , float scaling )` |
| [`math\transform\pffft_zconvolve`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft.h#L234) | `PFFFT_EXPORT void pffft_zconvolve ( const PFFFT_Setup * setup , const float * dft_a , const float * dft_b , float * dft_ab )` |
| [`math\transform\pffft_zconvolve_accumulate`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft.h#L206) | `PFFFT_EXPORT void pffft_zconvolve_accumulate ( const PFFFT_Setup * setup , const float * dft_a , const float * dft_b , float * dft_ab , float scaling )` |
| [`math\transform\pffft_zconvolve_no_accu`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft.h#L280) | `PFFFT_EXPORT void PFFFT_DEPRECATED pffft_zconvolve_no_accu ( const PFFFT_Setup * setup , const float * dft_a , const float * dft_b , float * dft_ab , float scaling )` |
| [`math\transform\pffft_zconvolve_scale`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft.h#L220) | `PFFFT_EXPORT void pffft_zconvolve_scale ( const PFFFT_Setup * setup , const float * dft_a , const float * dft_b , float * dft_ab , float scaling )` |
| [`math\transform\pffft_zconvolve_zp`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft.h#L275) | `PFFFT_EXPORT int pffft_zconvolve_zp ( const PFFFT_Setup * setup , const float * dft_x , const float * dft_hzp , float * dft_ab )` |
| [`math\transform\pffft_zreorder`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft.h#L192) | `PFFFT_EXPORT void pffft_zreorder ( const PFFFT_Setup * setup , const float * input , float * output , pffft_direction_t direction )` |

#### `pffft/pffft_double.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\transform\pffftd_aligned_free`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft_double.h#L314) | `PFFFT_EXPORT void pffftd_aligned_free ( void * )` |
| [`math\transform\pffftd_aligned_malloc`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft_double.h#L312) | `PFFFT_EXPORT void * pffftd_aligned_malloc ( size_t nb_bytes )` |
| [`math\transform\pffftd_destroy_setup`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft_double.h#L140) | `PFFFT_EXPORT void pffftd_destroy_setup ( PFFFTD_Setup * )` |
| [`math\transform\pffftd_is_power_of_two`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft_double.h#L304) | `PFFFT_EXPORT int pffftd_is_power_of_two ( int N )` |
| [`math\transform\pffftd_is_valid_size`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft_double.h#L286) | `PFFFT_EXPORT int pffftd_is_valid_size ( int N , pffft_transform_t cplx )` |
| [`math\transform\pffftd_min_fft_size`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft_double.h#L281) | `PFFFT_EXPORT int pffftd_min_fft_size ( pffft_transform_t transform )` |
| [`math\transform\pffftd_nearest_transform_size`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft_double.h#L292) | `PFFFT_EXPORT int pffftd_nearest_transform_size ( int N , pffft_transform_t cplx , int higher )` |
| [`math\transform\pffftd_new_setup`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft_double.h#L139) | `PFFFT_EXPORT PFFFTD_Setup * pffftd_new_setup ( int N , pffft_transform_t transform )` |
| [`math\transform\pffftd_next_power_of_two`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft_double.h#L300) | `PFFFT_EXPORT int pffftd_next_power_of_two ( int N )` |
| [`math\transform\pffftd_simd_arch`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft_double.h#L278) | `PFFFT_EXPORT const char * pffftd_simd_arch ( )` |
| [`math\transform\pffftd_simd_size`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft_double.h#L275) | `PFFFT_EXPORT int pffftd_simd_size ( )` |
| [`math\transform\pffftd_transform`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft_double.h#L161) | `PFFFT_EXPORT void pffftd_transform ( const PFFFTD_Setup * setup , const double * input , double * output , double * work , pffft_direction_t direction )` |
| [`math\transform\pffftd_transform_ordered`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft_double.h#L170) | `PFFFT_EXPORT void pffftd_transform_ordered ( const PFFFTD_Setup * setup , const double * input , double * output , double * work , pffft_direction_t direction )` |
| [`math\transform\pffftd_zconvert_zp`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft_double.h#L253) | `PFFFT_EXPORT int pffftd_zconvert_zp ( const PFFFTD_Setup * setup , const double * in , double * out , double scaling )` |
| [`math\transform\pffftd_zconvolve`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft_double.h#L226) | `PFFFT_EXPORT void pffftd_zconvolve ( const PFFFTD_Setup * setup , const double * dft_a , const double * dft_b , double * dft_ab )` |
| [`math\transform\pffftd_zconvolve_accumulate`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft_double.h#L198) | `PFFFT_EXPORT void pffftd_zconvolve_accumulate ( const PFFFTD_Setup * setup , const double * dft_a , const double * dft_b , double * dft_ab , double scaling )` |
| [`math\transform\pffftd_zconvolve_no_accu`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft_double.h#L272) | `PFFFT_EXPORT void PFFFT_DEPRECATED pffftd_zconvolve_no_accu ( const PFFFTD_Setup * setup , const double * dft_a , const double * dft_b , double * dft_ab , double scaling )` |
| [`math\transform\pffftd_zconvolve_scale`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft_double.h#L212) | `PFFFT_EXPORT void pffftd_zconvolve_scale ( const PFFFTD_Setup * setup , const double * dft_a , const double * dft_b , double * dft_ab , double scaling )` |
| [`math\transform\pffftd_zconvolve_zp`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft_double.h#L267) | `PFFFT_EXPORT int pffftd_zconvolve_zp ( const PFFFTD_Setup * setup , const double * dft_x , const double * dft_hzp , double * dft_ab )` |
| [`math\transform\pffftd_zreorder`](../../third_party/lmx_c99_compact/vendor/pffft/include/pffft/pffft_double.h#L184) | `PFFFT_EXPORT void pffftd_zreorder ( const PFFFTD_Setup * setup , const double * input , double * output , pffft_direction_t direction )` |

[Все группы операторов](../operators.ru.md)
