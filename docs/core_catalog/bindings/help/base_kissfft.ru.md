# base:kissfft — справка по методам

Закреплённая версия исходников: `131.1.0`. Лицензия: BSD-3-Clause.

<a id="example"></a>
## Пример на LMX · `kiss_fft_next_fast_size`

В сигнале 17 отсчётов. Для быстрого преобразования Фурье KissFFT подберём ближайшую длину, которая раскладывается на множители 2, 3 и 5.

```lm2
PaddingForTransform:
    return: int
    run:
        int: samples := 17
        int: length := math\transform\kissfft\kiss_fft_next_fast_size(samples)
        return: length - samples
```

Подходит 18, то есть 2 × 3 × 3. Метод возвращает число добавочных нулей. Здесь достаточно одного.

[`kiss_fft_next_fast_size`](#method-capi_4488a19c73e22051)

## Практические примеры

- [Спектры двух чередующихся каналов](#scenario-kissfft-interleaved-channels)
- [Разностный фильтр через спектр](#scenario-kissfft-linear-convolution)
- [Частота короткого вещественного сигнала](#scenario-kissfft-real-tone)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_99508543c44899a0"></a>
## `kfc_cleanup`

освободить все кэшированные object

### Аргументы

Без аргументов.

```c
void KISS_FFT_API kfc_cleanup ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`kfc_cleanup`](../math.lm2#L40156):**

```lm2
math\transform\kissfft\kfc_cleanup()
```

**Реализация C:** [kfc.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.c&lang=ru#line-63)

Источник: [kfc.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.h&lang=ru#line-47) · [Адаптер LMX: math.lm2:40151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40151) · [kfc.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.h&lang=ru#line-48) · [Адаптер LMX: math.lm2:40151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40151)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_efbe456a765fdfa1"></a>
## `kfc_fft`

передовой комплекс FFT

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nfft` | `int` | Число отсчётов одномерного преобразования Фурье. † |
| `fin` | `const: @kiss_fft_cpx` | Входной массив комплексных отсчётов преобразования Фурье. † |
| `fout` | `@kiss_fft_cpx` | Массив для записи преобразованных комплексных отсчётов. † |

```c
void KISS_FFT_API kfc_fft ( int nfft , const kiss_fft_cpx * fin , kiss_fft_cpx * fout )
```

**Нативный результат:** `void`.

**Форма вызова [`kfc_fft`](../math.lm2#L40031):**

```lm2
math\transform\kissfft\kfc_fft(input_nfft input_fin input_fout)
```

**Реализация C:** [kfc.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.c&lang=ru#line-75)

Источник: [kfc.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.h&lang=ru#line-42) · [Адаптер LMX: math.lm2:40022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40022) · [kfc.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.h&lang=ru#line-43) · [Адаптер LMX: math.lm2:40022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40022)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_4d486dcd91cde067"></a>
## `kfc_ifft`

обратный комплекс FFT

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nfft` | `int` | Число отсчётов одномерного преобразования Фурье. † |
| `fin` | `const: @kiss_fft_cpx` | Входной массив комплексных отсчётов преобразования Фурье. † |
| `fout` | `@kiss_fft_cpx` | Массив для записи преобразованных комплексных отсчётов. † |

```c
void KISS_FFT_API kfc_ifft ( int nfft , const kiss_fft_cpx * fin , kiss_fft_cpx * fout )
```

**Нативный результат:** `void`.

**Форма вызова [`kfc_ifft`](../math.lm2#L40039):**

```lm2
math\transform\kissfft\kfc_ifft(input_nfft input_fin input_fout)
```

**Реализация C:** [kfc.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.c&lang=ru#line-80)

Источник: [kfc.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.h&lang=ru#line-44) · [Адаптер LMX: math.lm2:40022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40022) · [kfc.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.h&lang=ru#line-45) · [Адаптер LMX: math.lm2:40022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40022)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_fe71bec71a4ba0fb"></a>
## `kiss_fft`

kiss_fft(cfg,in_out_buf)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cfg` | `kiss_fft_cfg` | Подготовленная конфигурация FFT с размерами, направлением и заранее вычисленными фазовыми множителями. † |
| `fin` | `const: @kiss_fft_cpx` | Входной массив комплексных отсчётов преобразования Фурье. † |
| `fout` | `@kiss_fft_cpx` | Массив для записи преобразованных комплексных отсчётов. † |

```c
void KISS_FFT_API kiss_fft ( kiss_fft_cfg cfg , const kiss_fft_cpx * fin , kiss_fft_cpx * fout )
```

**Нативный результат:** `void`.

**Форма вызова [`kiss_fft`](../math.lm2#L40054):**

```lm2
math\transform\kissfft\kiss_fft(input_cfg input_fin input_fout)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Выполните FFT для комплексного input buffer.
для прямого FFT fin должно быть f[0] , f[1] , ... ,f[nfft-1] fout будет F[0] , F[1] , ... ,F[nfft-1] Обратите внимание, что каждый элемент является сложным и доступен как f[k].r и f[k].i

</details>

**Реализация C:** [kiss_fft.c:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=ru#line-397)

Источник: [kiss_fft.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=ru#line-119) · [Адаптер LMX: math.lm2:40044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40044) · [kiss_fft.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=ru#line-129) · [Адаптер LMX: math.lm2:40044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40044)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

<a id="scenario-kissfft-linear-convolution"></a>
**Разностный фильтр через спектр**

Применим фильтр [1,−1] к отсчётам [1,2,3]. Линейная свёртка имеет четыре элемента, поэтому дополним оба входа нулями до длины 4. Преобразуем их в спектры, перемножим комплексные коэффициенты и выполним обратное преобразование.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

KissfftLinearConvolution:
    return: int
    run:
        [4]float: values := [1.0, 2.0, 3.0, 0.0]
        [4]float: taps := [1.0, -1.0, 0.0, 0.0]
        [4]float: expected := [1.0, 1.0, 1.0, -3.0]
        [4]math\transform\kissfft\kiss_fft_cpx: input
        [4]math\transform\kissfft\kiss_fft_cpx: filter
        [4]math\transform\kissfft\kiss_fft_cpx: a
        [4]math\transform\kissfft\kiss_fft_cpx: b
        [4]math\transform\kissfft\kiss_fft_cpx: product
        [4]math\transform\kissfft\kiss_fft_cpx: output
        int: i := 0
        while: i < 4
            input[i]\r := values[i]
            input[i]\i := 0.0
            filter[i]\r := taps[i]
            filter[i]\i := 0.0
            i := i + 1
        math\transform\kissfft\kiss_fft_cfg: forward := math\transform\kiss_fft_alloc(4 0 0 0)
        math\transform\kissfft\kiss_fft_cfg: inverse := math\transform\kiss_fft_alloc(4 1 0 0)
        Standard\assert(forward != 0)
        Standard\assert(inverse != 0)
        math\transform\kiss_fft(forward @input[0] @a[0])
        math\transform\kiss_fft(forward @filter[0] @b[0])
        i := 0
        while: i < 4
            product[i]\r := a[i]\r * b[i]\r - a[i]\i * b[i]\i
            product[i]\i := a[i]\r * b[i]\i + a[i]\i * b[i]\r
            i := i + 1
        math\transform\kiss_fft(inverse @product[0] @output[0])
        i := 0
        while: i < 4
            Standard\assert(math\fabs(output[i]\r / 4.0 - expected[i]) < 1e-5)
            Standard\assert(math\fabs(output[i]\i) < 1e-5)
            i := i + 1
        Standard\free(inverse)
        Standard\free(forward)
        Standard\puts("filtered samples = [1, 1, 1, -3]")
        return: 0
```

После деления результата обратного преобразования на 4 получаем [1,1,1,−3]. Дополнение нулями сохраняет линейную свёртку, а планы прямого и обратного преобразований освобождаются.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fkissfft-linear-convolution.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fkissfft-linear-convolution.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_8318dc5908d4364d"></a>
## `kiss_fft_alloc`

kiss_fft_alloc

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nfft` | `int` | Число отсчётов одномерного преобразования Фурье. † |
| `inverse_fft` | `int` | Ненулевое значение выбирает обратное преобразование Фурье, нуль — прямое. † |
| `mem` | `@` | Необязательная память вызывающего кода для конфигурации преобразования, используемая вместе с lenmem. † |
| `lenmem` | `@size_t` | Необязательный входной/выходной размер буфера конфигурации в байтах: вместимость на входе и требуемый/использованный размер на выходе. † |

**Тип результата LMX:** `kiss_fft_cfg`.

```c
kiss_fft_cfg KISS_FFT_API kiss_fft_alloc ( int nfft , int inverse_fft , void * mem , size_t * lenmem )
```

**Нативный результат:** `kiss_fft_cfg`.

**Форма вызова [`kiss_fft_alloc`](../math.lm2#L40001):**

```lm2
math\transform\kissfft\kiss_fft_alloc(input_nfft input_inverse_fft input_mem input_lenmem)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Инициализируйте buffer cfg/состояния алгоритма FFT (или IFFT).

типичное использование: kiss_fft_cfg mycfg=kiss_fft_alloc(1024,0,NULL,NULL);

return value из fft_alloc — это buffer cfg, используемый внутри процедуры fft или NULL.

Если lenmem равен NULL, то kiss_fft_alloc выделит buffer cfg с помощью malloc.
return value должно быть free()d, чтобы избежать утечек memory.

Состояние может быть помещено в предоставленный пользователем buffer 'mem':
Если lenmem не NULL, а mem не NULL и *lenmem достаточно велик, то function помещает cfg в mem и размер, используемый в *lenmem, и возвращает mem.

Если lenmem не NULL и (mem NULL или *lenmem недостаточно велик), то function возвращает NULL и помещает минимальный размер buffer cfg в *lenmem.

Вызываемая пользователем function для выделения всего необходимого места для хранения FFT.

return value — это непрерывный блок memory, выделенный с помощью malloc.  Таким образом, его можно освободить с помощью free(), а не с помощью function, специфичной для kiss_fft.

</details>

**Реализация C:** [kiss_fft.c:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=ru#line-337)

Источник: [kiss_fft.c:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=ru#line-330) · [kiss_fft.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=ru#line-94) · [Адаптер LMX: math.lm2:39988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39988) · [kiss_fft.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=ru#line-117) · [Адаптер LMX: math.lm2:39988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39988)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_6b5e51bf4cb6ae9f"></a>
## `kiss_fft_cleanup`

Очищает часть memory, которая управляется внутри. Вызывать не обязательно, но перед выходом вы можете очистить выходные данные compiler.

### Аргументы

Без аргументов.

```c
void KISS_FFT_API kiss_fft_cleanup ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`kiss_fft_cleanup`](../math.lm2#L40163):**

```lm2
math\transform\kissfft\kiss_fft_cleanup()
```

**Реализация C:** [kiss_fft.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=ru#line-403)

Источник: [kiss_fft.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=ru#line-140) · [Адаптер LMX: math.lm2:40151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40151) · [kiss_fft.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=ru#line-144) · [Адаптер LMX: math.lm2:40151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40151)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_4488a19c73e22051"></a>
## `kiss_fft_next_fast_size`

Возвращает наименьшее integer k, такое, что k>=n и k имеет только множители "fast" (2,3,5)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Минимальная длина преобразования; результат — ближайшая допустимая длина с простыми множителями только 2, 3 и 5. † |

**Тип результата LMX:** `int`.

```c
int KISS_FFT_API kiss_fft_next_fast_size ( int n )
```

**Нативный результат:** `int`.

**Пример LMX:**

```lm2
math\transform\kissfft\kiss_fft_next_fast_size(17)
```

Ожидаемый результат — `18`.

**Форма вызова [`kiss_fft_next_fast_size`](../math.lm2#L39886):**

```lm2
math\transform\kissfft\kiss_fft_next_fast_size(input_n)
```

**Реализация C:** [kiss_fft.c:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=ru#line-408)

Источник: [kiss_fft.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=ru#line-147) · [Адаптер LMX: math.lm2:39880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39880) · [kiss_fft.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=ru#line-150) · [Адаптер LMX: math.lm2:39880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39880)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_55a4d7c587d73fca"></a>
## `kiss_fft_stride`

Более общая версия вышеуказанной function. Он считывает входные данные из каждой N-й выборки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cfg` | `kiss_fft_cfg` | Подготовленная конфигурация FFT с размерами, направлением и заранее вычисленными фазовыми множителями. † |
| `fin` | `const: @kiss_fft_cpx` | Входной массив комплексных отсчётов преобразования Фурье. † |
| `fout` | `@kiss_fft_cpx` | Массив для записи преобразованных комплексных отсчётов. † |
| `fin_stride` | `int` | Расстояние между последовательными входными отсчётами в комплексных элементах. † |

```c
void KISS_FFT_API kiss_fft_stride ( kiss_fft_cfg cfg , const kiss_fft_cpx * fin , kiss_fft_cpx * fout , int fin_stride )
```

**Нативный результат:** `void`.

**Форма вызова [`kiss_fft_stride`](../math.lm2#L40071):**

```lm2
math\transform\kissfft\kiss_fft_stride(input_cfg input_fin input_fout input_fin_stride)
```

**Реализация C:** [kiss_fft.c:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=ru#line-371)

Источник: [kiss_fft.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=ru#line-131) · [Адаптер LMX: math.lm2:40059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40059) · [kiss_fft.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=ru#line-134) · [Адаптер LMX: math.lm2:40059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40059)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

<a id="scenario-kissfft-interleaved-channels"></a>
**Спектры двух чередующихся каналов**

В буфере чередуются отсчёты левого [1,0,−1,0] и правого [2,2,2,2] каналов. stride=2 позволяет читать каждый второй элемент прямо из общего буфера. Для второго канала сдвинем начальный указатель на один элемент.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

KissfftInterleavedChannels:
    return: int
    run:
        [8]float: values := [1.0, 2.0, 0.0, 2.0, -1.0, 2.0, 0.0, 2.0]
        [8]math\transform\kissfft\kiss_fft_cpx: interleaved
        [4]math\transform\kissfft\kiss_fft_cpx: left
        [4]math\transform\kissfft\kiss_fft_cpx: right
        int: i := 0
        while: i < 8
            interleaved[i]\r := values[i]
            interleaved[i]\i := 0.0
            i := i + 1
        math\transform\kissfft\kiss_fft_cfg: plan := math\transform\kiss_fft_alloc(4 0 0 0)
        Standard\assert(plan != 0)
        math\transform\kiss_fft_stride(plan @interleaved[0] @left[0] 2)
        math\transform\kiss_fft_stride(plan @interleaved[1] @right[0] 2)
        Standard\assert(math\fabs(left[0]\r) < 1e-5)
        Standard\assert(math\fabs(left[1]\r - 2.0) < 1e-5)
        Standard\assert(math\fabs(right[0]\r - 8.0) < 1e-5)
        i := 1
        while: i < 4
            Standard\assert(math\fabs(right[i]\r) < 1e-5)
            Standard\assert(math\fabs(right[i]\i) < 1e-5)
            i := i + 1
        Standard\free(plan)
        Standard\puts("left bin 1 = 2; right DC = 8")
        return: 0
```

У левого канала коэффициент номер 1 равен 2, у правого постоянная составляющая равна 8. Остальные проверяемые компоненты равны нулю; разделять буфер на две копии не понадобилось.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fkissfft-interleaved-channels.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fkissfft-interleaved-channels.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_c4861bb39d1b570d"></a>
## `kiss_fftnd`

Это работает, рассматривая одно измерение за раз.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cfg` | `kiss_fftnd_cfg` | Подготовленная конфигурация FFT с размерами, направлением и заранее вычисленными фазовыми множителями. † |
| `fin` | `const: @kiss_fft_cpx` | Входной массив комплексных отсчётов преобразования Фурье. † |
| `fout` | `@kiss_fft_cpx` | Массив для записи преобразованных комплексных отсчётов. † |

```c
void KISS_FFT_API kiss_fftnd ( kiss_fftnd_cfg cfg , const kiss_fft_cpx * fin , kiss_fft_cpx * fout )
```

**Нативный результат:** `void`.

**Форма вызова [`kiss_fftnd`](../math.lm2#L40086):**

```lm2
math\transform\kissfft\kiss_fftnd(input_cfg input_fin input_fout)
```

<details>
<summary>Подробности из документации библиотеки</summary>

По сути, каждый этап начинается с преобразования матрицы в 2d-матрицу DixSi.
Из каждого столбца берется БПФ размера Di, транспонируя матрицу по мере ее продвижения.

Вот пример 3-d:
Возьмем матрицу 2x3x4, расположенную в memory в виде непрерывного buffer [ [ [ a b c d ] [ e f g h ] [ i j k l ] ] [ [ m n o p ] [ q r s t ] [ u v w x ] ] ]

Этап 0 ( D=2): обрабатывать buffer как матрицу 2x12 [[a b ... k l] [m n ... w x] ]

FFT каждый столбец размером 2.
Транспонируйте матрицу одновременно с помощью kiss_fft_stride.

[ [ а+м а-м ] [ б+н б-н] ...
[ k+w k-w ] [ l+x l-x ] ]

Примечание fft([x y]) == [x+y x-y]

Этап 1 ( D=3) обрабатывает buffer (выходные данные этапа D=2) как матрицу 3x8, [ [ a+ma a-m b+n b-n c+o c-o d+p d-p ] [ e+q e-q f+r f-r g+s g-s h+t h-t ] [ i+u i-u j+v j-v k+w k-w l+x l-x ] ]

И выполните БПФ (размер = 3) для каждого из столбцов, как указано выше, транспонируя матрицу по мере ее выполнения.  Результатом этапа 1 является (Легенда: ap = [ a+m e+q i+u ] am = [ a-m e-q i-u ] )

[ [ sum(ap) fft(ap)[0] fft(ap)[1] ] [ sum(am) fft(am)[0] fft(am)[1] ] [ sum(bp) fft(bp)[0] fft(bp)[1] ] [ sum(bm) fft(bm)[0] fft(bm)[1] ] [ sum(cp) fft(cp)[0] fft(cp)[1] ] [ сумма(см) fft(см)[0] fft(см)[1] ] [ сумма(dp) fft(dp)[0] fft(dp)[1] ] [ сумма(дм) fft(дм)[0] ффт(дм)[1] ] ]

Этап 2 ( D=4) обрабатывает этот buffer как матрицу 4*6 , [ [ sum(ap) fft(ap)[0] fft(ap)[1] sum(am) fft(am)[0] fft(am)[1] ] [ sum(bp) fft(bp)[0] fft(bp)[1] sum(bm) fft(bm)[0] fft(bm)[1] ] [sum(cp) fft(cp)[0] fft(cp)[1] sum(см) fft(см)[0] fft(см)[1] ]
[ sum(dp) fft(dp)[0] fft(dp)[1] sum(dm) fft(dm)[0] fft(dm)[1] ] ]

Затем выполняет БПФ для каждого столбца, транспонируя по мере его выполнения.

Полученная матрица представляет собой 3d FFT входной матрицы 2x3x4.

Для проверки работоспособности обратите внимание, что первый элемент выходных данных конечного этапа (термин DC) — это sum( [ sum(ap) sum(bp) sum(cp) sum(dp) ]) , т. е. суммирование всех входных элементов 24.

</details>

**Реализация C:** [kiss_fftnd.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftnd.c&lang=ru#line-156)

Источник: [kiss_fftnd.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftnd.c&lang=ru#line-94) · [kiss_fftnd.h:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftnd.h&lang=ru#line-21) · [Адаптер LMX: math.lm2:40076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40076)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_e00b29335be3d451"></a>
## `kiss_fftnd_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dims` | `const: @int` | Массив размеров преобразования, по одному размеру для каждой из ndims осей. † |
| `ndims` | `int` | Количество элементов `dims`. † |
| `inverse_fft` | `int` | Ненулевое значение выбирает обратное преобразование Фурье, нуль — прямое. † |
| `mem` | `@` | Необязательная память вызывающего кода для конфигурации преобразования, используемая вместе с lenmem. † |
| `lenmem` | `@size_t` | Необязательный входной/выходной размер буфера конфигурации в байтах: вместимость на входе и требуемый/использованный размер на выходе. † |

**Тип результата LMX:** `kiss_fftnd_cfg`.

```c
kiss_fftnd_cfg KISS_FFT_API kiss_fftnd_alloc ( const int * dims , int ndims , int inverse_fft , void * mem , size_t * lenmem )
```

**Нативный результат:** `kiss_fftnd_cfg`.

**Форма вызова [`kiss_fftnd_alloc`](../math.lm2#L39965):**

```lm2
math\transform\kissfft\kiss_fftnd_alloc(input_dims input_ndims input_inverse_fft input_mem input_lenmem)
```

**Реализация C:** [kiss_fftnd.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftnd.c&lang=ru#line-20)

Источник: [kiss_fftnd.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftnd.h&lang=ru#line-20) · [Адаптер LMX: math.lm2:39951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39951)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_4ca8e1bfccf3006f"></a>
## `kiss_fftndr`

dims[0] должны быть четными

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cfg` | `kiss_fftndr_cfg` | Подготовленная конфигурация FFT с размерами, направлением и заранее вычисленными фазовыми множителями. † |
| `timedata` | `const: @kiss_fft_scalar` | Входные вещественные отсчёты во временной или пространственной области. † |
| `freqdata` | `@kiss_fft_cpx` | Выходной комплексный спектр преобразования вещественных отсчётов. † |

```c
void KISS_FFT_API kiss_fftndr ( kiss_fftndr_cfg cfg , const kiss_fft_scalar * timedata , kiss_fft_cpx * freqdata )
```

**Нативный результат:** `void`.

**Форма вызова [`kiss_fftndr`](../math.lm2#L40117):**

```lm2
math\transform\kissfft\kiss_fftndr(input_cfg input_timedata input_freqdata)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если вы не хотите выделять пространство, используйте mem = lenmem = NULL.

</details>

**Реализация C:** [kiss_fftndr.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.c&lang=ru#line-74)

Источник: [kiss_fftndr.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.h&lang=ru#line-24) · [Адаптер LMX: math.lm2:40107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40107) · [kiss_fftndr.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.h&lang=ru#line-31) · [Адаптер LMX: math.lm2:40107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40107)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_853c2de1df470a8e"></a>
## `kiss_fftndr_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dims` | `const: @int` | Массив размеров преобразования, по одному размеру для каждой из ndims осей. † |
| `ndims` | `int` | Количество элементов `dims`. † |
| `inverse_fft` | `int` | Ненулевое значение выбирает обратное преобразование Фурье, нуль — прямое. † |
| `mem` | `@` | Необязательная память вызывающего кода для конфигурации преобразования, используемая вместе с lenmem. † |
| `lenmem` | `@size_t` | Необязательный входной/выходной размер буфера конфигурации в байтах: вместимость на входе и требуемый/использованный размер на выходе. † |

**Тип результата LMX:** `kiss_fftndr_cfg`.

```c
kiss_fftndr_cfg KISS_FFT_API kiss_fftndr_alloc ( const int * dims , int ndims , int inverse_fft , void * mem , size_t * lenmem )
```

**Нативный результат:** `kiss_fftndr_cfg`.

**Форма вызова [`kiss_fftndr_alloc`](../math.lm2#L39983):**

```lm2
math\transform\kissfft\kiss_fftndr_alloc(input_dims input_ndims input_inverse_fft input_mem input_lenmem)
```

**Реализация C:** [kiss_fftndr.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.c&lang=ru#line-30)

Источник: [kiss_fftndr.h:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.h&lang=ru#line-23) · [Адаптер LMX: math.lm2:39969](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39969)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_4214401cc8fa50ce"></a>
## `kiss_fftndri`

входные временные данные имеют dims[0] X dims[1] X ... X dims[ndims-1] скалярные точки выходные данные частоты имеют dims[0] X dims[1] X ... X dims[ndims-1]/2+1 комплексные точки

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cfg` | `kiss_fftndr_cfg` | Подготовленная конфигурация FFT с размерами, направлением и заранее вычисленными фазовыми множителями. † |
| `freqdata` | `const: @kiss_fft_cpx` | Входной комплексный спектр для обратного вещественного преобразования. † |
| `timedata` | `@kiss_fft_scalar` | Массив вещественных отсчётов, восстанавливаемых обратным преобразованием. † |

```c
void KISS_FFT_API kiss_fftndri ( kiss_fftndr_cfg cfg , const kiss_fft_cpx * freqdata , kiss_fft_scalar * timedata )
```

**Нативный результат:** `void`.

**Форма вызова [`kiss_fftndri`](../math.lm2#L40102):**

```lm2
math\transform\kissfft\kiss_fftndri(input_cfg input_freqdata input_timedata)
```

**Реализация C:** [kiss_fftndr.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.c&lang=ru#line-100)

Источник: [kiss_fftndr.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.h&lang=ru#line-35) · [Адаптер LMX: math.lm2:40091](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40091) · [kiss_fftndr.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.h&lang=ru#line-40) · [Адаптер LMX: math.lm2:40091](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40091)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_a3e765d3dfc10e81"></a>
## `kiss_fftr`

нффт должно быть четным

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cfg` | `kiss_fftr_cfg` | Подготовленная конфигурация FFT с размерами, направлением и заранее вычисленными фазовыми множителями. † |
| `timedata` | `const: @kiss_fft_scalar` | Входные вещественные отсчёты во временной или пространственной области. † |
| `freqdata` | `@kiss_fft_cpx` | Выходной комплексный спектр преобразования вещественных отсчётов. † |

```c
void KISS_FFT_API kiss_fftr ( kiss_fftr_cfg cfg , const kiss_fft_scalar * timedata , kiss_fft_cpx * freqdata )
```

**Нативный результат:** `void`.

**Форма вызова [`kiss_fftr`](../math.lm2#L40147):**

```lm2
math\transform\kissfft\kiss_fftr(input_cfg input_timedata input_freqdata)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если вы не хотите выделять пространство, используйте mem = lenmem = NULL.

</details>

**Реализация C:** [kiss_fftr.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.c&lang=ru#line-63)

Источник: [kiss_fftr.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.h&lang=ru#line-30) · [Адаптер LMX: math.lm2:40137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40137) · [kiss_fftr.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.h&lang=ru#line-37) · [Адаптер LMX: math.lm2:40137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40137)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

<a id="scenario-kissfft-real-tone"></a>
**Частота короткого вещественного сигнала**

Восемь отсчётов [1,0,−1,0,1,0,−1,0] содержат два периода косинуса. Вещественное быстрое преобразование Фурье переводит их в пять комплексных частотных коэффициентов. Затем обратное преобразование и деление на восемь восстанавливают отсчёты.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

KissfftRealTone:
    return: int
    run:
        [8]math\transform\kissfft\kiss_fft_scalar: input := [1.0, 0.0, -1.0, 0.0, 1.0, 0.0, -1.0, 0.0]
        [8]math\transform\kissfft\kiss_fft_scalar: restored
        [5]math\transform\kissfft\kiss_fft_cpx: spectrum
        math\transform\kissfft\kiss_fftr_cfg: forward := math\transform\kiss_fftr_alloc(8 0 0 0)
        math\transform\kissfft\kiss_fftr_cfg: inverse := math\transform\kiss_fftr_alloc(8 1 0 0)
        Standard\assert(forward != 0)
        Standard\assert(inverse != 0)
        math\transform\kiss_fftr(forward @input[0] @spectrum[0])
        int: k := 0
        while: k < 5
            float: expected := 0.0
            if: k = 2
                expected := 4.0
            Standard\assert(math\fabs(spectrum[k]\r - expected) < 1e-5)
            Standard\assert(math\fabs(spectrum[k]\i) < 1e-5)
            k := k + 1
        math\transform\kiss_fftri(inverse @spectrum[0] @restored[0])
        int: i := 0
        while: i < 8
            Standard\assert(math\fabs(restored[i] / 8.0 - input[i]) < 1e-5)
            i := i + 1
        Standard\free(inverse)
        Standard\free(forward)
        Standard\puts("bin 2 = 4; eight samples restored")
        return: 0
```

Единственный ненулевой коэффициент в сохранённой половине спектра имеет номер 2 и значение 4. Восстановленные отсчёты совпадают с входными; оба плана преобразования освобождаются после работы.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fkissfft-real-tone.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fkissfft-real-tone.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_1bd7eeaf6e1b9b01"></a>
## `kiss_fftr_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nfft` | `int` | Число отсчётов одномерного преобразования Фурье. † |
| `inverse_fft` | `int` | Ненулевое значение выбирает обратное преобразование Фурье, нуль — прямое. † |
| `mem` | `@` | Необязательная память вызывающего кода для конфигурации преобразования, используемая вместе с lenmem. † |
| `lenmem` | `@size_t` | Необязательный входной/выходной размер буфера конфигурации в байтах: вместимость на входе и требуемый/использованный размер на выходе. † |

**Тип результата LMX:** `kiss_fftr_cfg`.

```c
kiss_fftr_cfg KISS_FFT_API kiss_fftr_alloc ( int nfft , int inverse_fft , void * mem , size_t * lenmem )
```

**Нативный результат:** `kiss_fftr_cfg`.

**Форма вызова [`kiss_fftr_alloc`](../math.lm2#L40017):**

```lm2
math\transform\kissfft\kiss_fftr_alloc(input_nfft input_inverse_fft input_mem input_lenmem)
```

**Реализация C:** [kiss_fftr.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.c&lang=ru#line-21)

Источник: [kiss_fftr.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.h&lang=ru#line-29) · [Адаптер LMX: math.lm2:40005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40005)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_f184bbf783bbdf1e"></a>
## `kiss_fftri`

Входные данные времени имеют скалярные точки nfft. Выходные данные частоты имеют комплексные точки nfft/2+1 .

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cfg` | `kiss_fftr_cfg` | Подготовленная конфигурация FFT с размерами, направлением и заранее вычисленными фазовыми множителями. † |
| `freqdata` | `const: @kiss_fft_cpx` | Входной комплексный спектр для обратного вещественного преобразования. † |
| `timedata` | `@kiss_fft_scalar` | Массив вещественных отсчётов, восстанавливаемых обратным преобразованием. † |

```c
void KISS_FFT_API kiss_fftri ( kiss_fftr_cfg cfg , const kiss_fft_cpx * freqdata , kiss_fft_scalar * timedata )
```

**Нативный результат:** `void`.

**Форма вызова [`kiss_fftri`](../math.lm2#L40132):**

```lm2
math\transform\kissfft\kiss_fftri(input_cfg input_freqdata input_timedata)
```

**Реализация C:** [kiss_fftr.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.c&lang=ru#line-119)

Источник: [kiss_fftr.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:40122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40122) · [kiss_fftr.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.h&lang=ru#line-43) · [Адаптер LMX: math.lm2:40122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40122)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)
