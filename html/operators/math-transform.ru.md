# Преобразования сигналов

Преобразования сигналов — библиотеки KISS FFT, PFFFT и wavelib.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\transform`.

Перед преобразованием задайте длину, направление и вещественный или комплексный формат. Повторные преобразования одного размера используют подготовленный план. Wavelet-преобразования дополнительно выбирают wavelet и уровни разложения.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| KISS FFT | [Справка](../../docs/core_catalog/bindings/base_kissfft.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L39877) | Компактное FFT со смешанными основаниями. |
| wavelib | [Справка](../../docs/core_catalog/bindings/base_wavelib.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L40925) | Дискретные, пакетные и непрерывные вейвлет-преобразования. |
| PFFFT | [Справка](../../docs/core_catalog/bindings/numeric_extra_pffft.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L40196) | FFT одинарной и двойной точности с выровненными буферами и ограничениями размера для конкретного преобразования. |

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

- [`math\transform\fft_init`](../../docs/core_catalog/bindings/math.lm2#L41035)

  hsfft.c

  **Форма вызова [`fft_init`](../../docs/core_catalog/bindings/math.lm2#L41035):**

  ```lm2
  math\transform\wavelib\fft_init(input_N input_sgn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создано: апрель 14, 2013
  Автор: Рафат Хусейн

  </details>

  **Реализация C:** [hsfft.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fhsfft.c&lang=ru#line-11)

  Источник: [hsfft.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fhsfft.c&lang=ru#line-1) · [wavelib.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-52) · [Адаптер LMX: math.lm2:41027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41027)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_f17cead4809255ae).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:52 (wavelib: fft_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-52) · [Адаптер LMX: math.lm2:41027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41027)

- [`math\transform\fft_real_init`](../../docs/core_catalog/bindings/math.lm2#L41047)

  реальный.с

  **Форма вызова [`fft_real_init`](../../docs/core_catalog/bindings/math.lm2#L41047):**

  ```lm2
  math\transform\wavelib\fft_real_init(input_N input_sgn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создано: апрель 20, 2013
  Автор: Рафат Хусейн

  </details>

  **Реализация C:** [real.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Freal.c&lang=ru#line-10)

  Источник: [real.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Freal.c&lang=ru#line-1) · [wavelib.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-65) · [Адаптер LMX: math.lm2:41039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41039)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_f9816f5992956126).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:65 (wavelib: fft_real_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-65) · [Адаптер LMX: math.lm2:41039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41039)

- [`math\transform\kfc_fft`](../../docs/core_catalog/bindings/math.lm2#L40031)

  передовой комплекс FFT

  **Форма вызова [`kfc_fft`](../../docs/core_catalog/bindings/math.lm2#L40031):**

  ```lm2
  math\transform\kissfft\kfc_fft(input_nfft input_fin input_fout)
  ```

  **Реализация C:** [kfc.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.c&lang=ru#line-75)

  Источник: [kfc.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.h&lang=ru#line-42) · [Адаптер LMX: math.lm2:40022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40022) · [kfc.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.h&lang=ru#line-43) · [Адаптер LMX: math.lm2:40022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40022)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_efbe456a765fdfa1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kfc_ifft`](../../docs/core_catalog/bindings/math.lm2#L40039)

  обратный комплекс FFT

  **Форма вызова [`kfc_ifft`](../../docs/core_catalog/bindings/math.lm2#L40039):**

  ```lm2
  math\transform\kissfft\kfc_ifft(input_nfft input_fin input_fout)
  ```

  **Реализация C:** [kfc.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.c&lang=ru#line-80)

  Источник: [kfc.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.h&lang=ru#line-44) · [Адаптер LMX: math.lm2:40022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40022) · [kfc.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.h&lang=ru#line-45) · [Адаптер LMX: math.lm2:40022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40022)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_4d486dcd91cde067).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fft`](../../docs/core_catalog/bindings/math.lm2#L40054)

  kiss_fft(cfg,in_out_buf)

  **Форма вызова [`kiss_fft`](../../docs/core_catalog/bindings/math.lm2#L40054):**

  ```lm2
  math\transform\kissfft\kiss_fft(input_cfg input_fin input_fout)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выполните FFT для комплексного input buffer.
  для прямого FFT fin должно быть f[0] , f[1] , ... ,f[nfft-1] fout будет F[0] , F[1] , ... ,F[nfft-1] Обратите внимание, что каждый элемент является сложным и доступен как f[k].r и f[k].i

  </details>

  **Реализация C:** [kiss_fft.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=ru#line-397)

  Источник: [kiss_fft.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=ru#line-119) · [Адаптер LMX: math.lm2:40044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40044) · [kiss_fft.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=ru#line-129) · [Адаптер LMX: math.lm2:40044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40044)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_fe71bec71a4ba0fb).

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

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fkissfft-linear-convolution.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fkissfft-linear-convolution.lm3&lang=ru&ref=main#line-1)

- [`math\transform\kiss_fft_alloc`](../../docs/core_catalog/bindings/math.lm2#L40001)

  kiss_fft_alloc

  **Форма вызова [`kiss_fft_alloc`](../../docs/core_catalog/bindings/math.lm2#L40001):**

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

  **Реализация C:** [kiss_fft.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=ru#line-337)

  Источник: [kiss_fft.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=ru#line-330) · [kiss_fft.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=ru#line-94) · [Адаптер LMX: math.lm2:39988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39988)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_8318dc5908d4364d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fft_cleanup`](../../docs/core_catalog/bindings/math.lm2#L40163)

  Очищает часть memory, которая управляется внутри. Вызывать не обязательно, но перед выходом вы можете очистить выходные данные compiler.

  **Форма вызова [`kiss_fft_cleanup`](../../docs/core_catalog/bindings/math.lm2#L40163):**

  ```lm2
  math\transform\kissfft\kiss_fft_cleanup()
  ```

  **Реализация C:** [kiss_fft.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=ru#line-403)

  Источник: [kiss_fft.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=ru#line-140) · [Адаптер LMX: math.lm2:40151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40151) · [kiss_fft.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=ru#line-144) · [Адаптер LMX: math.lm2:40151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40151)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_6b5e51bf4cb6ae9f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fft_next_fast_size`](../../docs/core_catalog/bindings/math.lm2#L39886)

  Возвращает наименьшее integer k, такое, что k>=n и k имеет только множители "fast" (2,3,5)

  **Пример LMX:**

  ```lm2
  math\transform\kissfft\kiss_fft_next_fast_size(17)
  ```

  Ожидаемый результат — `18`.

  **Форма вызова [`kiss_fft_next_fast_size`](../../docs/core_catalog/bindings/math.lm2#L39886):**

  ```lm2
  math\transform\kissfft\kiss_fft_next_fast_size(input_n)
  ```

  **Реализация C:** [kiss_fft.c:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=ru#line-408)

  Источник: [kiss_fft.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=ru#line-147) · [Адаптер LMX: math.lm2:39880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39880) · [kiss_fft.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=ru#line-150) · [Адаптер LMX: math.lm2:39880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39880)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_4488a19c73e22051).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fft_stride`](../../docs/core_catalog/bindings/math.lm2#L40071)

  Более общая версия вышеуказанной function. Он считывает входные данные из каждой N-й выборки.

  **Форма вызова [`kiss_fft_stride`](../../docs/core_catalog/bindings/math.lm2#L40071):**

  ```lm2
  math\transform\kissfft\kiss_fft_stride(input_cfg input_fin input_fout input_fin_stride)
  ```

  **Реализация C:** [kiss_fft.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=ru#line-371)

  Источник: [kiss_fft.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=ru#line-131) · [Адаптер LMX: math.lm2:40059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40059) · [kiss_fft.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=ru#line-134) · [Адаптер LMX: math.lm2:40059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40059)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_55a4d7c587d73fca).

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

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fkissfft-interleaved-channels.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fkissfft-interleaved-channels.lm3&lang=ru&ref=main#line-1)

- [`math\transform\kiss_fftnd`](../../docs/core_catalog/bindings/math.lm2#L40086)

  Это работает, рассматривая одно измерение за раз.

  **Форма вызова [`kiss_fftnd`](../../docs/core_catalog/bindings/math.lm2#L40086):**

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

  **Реализация C:** [kiss_fftnd.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftnd.c&lang=ru#line-156)

  Источник: [kiss_fftnd.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftnd.c&lang=ru#line-94) · [kiss_fftnd.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftnd.h&lang=ru#line-21) · [Адаптер LMX: math.lm2:40076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40076)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_c4861bb39d1b570d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fftnd_alloc`](../../docs/core_catalog/bindings/math.lm2#L39965)

  **Форма вызова [`kiss_fftnd_alloc`](../../docs/core_catalog/bindings/math.lm2#L39965):**

  ```lm2
  math\transform\kissfft\kiss_fftnd_alloc(input_dims input_ndims input_inverse_fft input_mem input_lenmem)
  ```

  **Реализация C:** [kiss_fftnd.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftnd.c&lang=ru#line-20)

  Источник: [kiss_fftnd.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftnd.h&lang=ru#line-20) · [Адаптер LMX: math.lm2:39951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39951)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_e00b29335be3d451).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fftndr`](../../docs/core_catalog/bindings/math.lm2#L40117)

  dims[0] должны быть четными

  **Форма вызова [`kiss_fftndr`](../../docs/core_catalog/bindings/math.lm2#L40117):**

  ```lm2
  math\transform\kissfft\kiss_fftndr(input_cfg input_timedata input_freqdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если вы не хотите выделять пространство, используйте mem = lenmem = NULL.

  </details>

  **Реализация C:** [kiss_fftndr.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.c&lang=ru#line-74)

  Источник: [kiss_fftndr.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.h&lang=ru#line-24) · [Адаптер LMX: math.lm2:40107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40107) · [kiss_fftndr.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.h&lang=ru#line-31) · [Адаптер LMX: math.lm2:40107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40107)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_4ca8e1bfccf3006f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fftndr_alloc`](../../docs/core_catalog/bindings/math.lm2#L39983)

  **Форма вызова [`kiss_fftndr_alloc`](../../docs/core_catalog/bindings/math.lm2#L39983):**

  ```lm2
  math\transform\kissfft\kiss_fftndr_alloc(input_dims input_ndims input_inverse_fft input_mem input_lenmem)
  ```

  **Реализация C:** [kiss_fftndr.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.c&lang=ru#line-30)

  Источник: [kiss_fftndr.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.h&lang=ru#line-23) · [Адаптер LMX: math.lm2:39969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39969)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_853c2de1df470a8e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fftndri`](../../docs/core_catalog/bindings/math.lm2#L40102)

  входные временные данные имеют dims[0] X dims[1] X ... X dims[ndims-1] скалярные точки выходные данные частоты имеют dims[0] X dims[1] X ... X dims[ndims-1]/2+1 комплексные точки

  **Форма вызова [`kiss_fftndri`](../../docs/core_catalog/bindings/math.lm2#L40102):**

  ```lm2
  math\transform\kissfft\kiss_fftndri(input_cfg input_freqdata input_timedata)
  ```

  **Реализация C:** [kiss_fftndr.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.c&lang=ru#line-100)

  Источник: [kiss_fftndr.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.h&lang=ru#line-35) · [Адаптер LMX: math.lm2:40091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40091) · [kiss_fftndr.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.h&lang=ru#line-40) · [Адаптер LMX: math.lm2:40091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40091)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_4214401cc8fa50ce).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fftr`](../../docs/core_catalog/bindings/math.lm2#L40147)

  нффт должно быть четным

  **Форма вызова [`kiss_fftr`](../../docs/core_catalog/bindings/math.lm2#L40147):**

  ```lm2
  math\transform\kissfft\kiss_fftr(input_cfg input_timedata input_freqdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если вы не хотите выделять пространство, используйте mem = lenmem = NULL.

  </details>

  **Реализация C:** [kiss_fftr.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.c&lang=ru#line-63)

  Источник: [kiss_fftr.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.h&lang=ru#line-30) · [Адаптер LMX: math.lm2:40137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40137) · [kiss_fftr.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.h&lang=ru#line-37) · [Адаптер LMX: math.lm2:40137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40137)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_a3e765d3dfc10e81).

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

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fkissfft-real-tone.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fkissfft-real-tone.lm3&lang=ru&ref=main#line-1)

- [`math\transform\kiss_fftr_alloc`](../../docs/core_catalog/bindings/math.lm2#L40017)

  **Форма вызова [`kiss_fftr_alloc`](../../docs/core_catalog/bindings/math.lm2#L40017):**

  ```lm2
  math\transform\kissfft\kiss_fftr_alloc(input_nfft input_inverse_fft input_mem input_lenmem)
  ```

  **Реализация C:** [kiss_fftr.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.c&lang=ru#line-21)

  Источник: [kiss_fftr.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.h&lang=ru#line-29) · [Адаптер LMX: math.lm2:40005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40005)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_1bd7eeaf6e1b9b01).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fftri`](../../docs/core_catalog/bindings/math.lm2#L40132)

  Входные данные времени имеют скалярные точки nfft. Выходные данные частоты имеют комплексные точки nfft/2+1 .

  **Форма вызова [`kiss_fftri`](../../docs/core_catalog/bindings/math.lm2#L40132):**

  ```lm2
  math\transform\kissfft\kiss_fftri(input_cfg input_freqdata input_timedata)
  ```

  **Реализация C:** [kiss_fftr.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.c&lang=ru#line-119)

  Источник: [kiss_fftr.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:40122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40122) · [kiss_fftr.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.h&lang=ru#line-43) · [Адаптер LMX: math.lm2:40122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40122)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_f184bbf783bbdf1e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\pffastconv_apply`](../../docs/core_catalog/bindings/math.lm2#L40366)

  Выполните быструю свертку.

  **Форма вызова [`pffastconv_apply`](../../docs/core_catalog/bindings/math.lm2#L40366):**

  ```lm2
  math\transform\pffft\pffastconv_apply(input_s input_input input_inputLen input_output input_applyFlush)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  'input' и 'output' не нуждаются в выравнивании - если какой-либо из PFFASTCONV_DIRECT_INP или PFFASTCONV_DIRECT_OUT не установлен в 'flags'.

  inputLen > , разрешен выход 'blockLen' (из pffastconv_new_setup()).
  в этом случае для обработки ввода [] внутри вызывается несколько БПФ.

  Вектор 'output' должен иметь размер >= (inputLen - filterLen + 1)

  установите bool опцию 'applyFlush' для обработки полного ввода[].
  с помощью этой опции также обрабатываются «хвостовые выборки» входных данных.
  Это может быть неэффективно, поскольку FFT вызывается для создания меньшего количества выходных выборок, чем это возможно.
  Эта опция полезна для обработки последних выборок входных данных (файла) или для уменьшения задержки.

  return value — это количество произведенных выборок в выходных данных [].
  такое же количество выборок обрабатывается из input[]. чтобы продолжить обработку, вызывающая сторона должна сохранить/переместить оставшиеся выборки ввода[].

  </details>

  **Реализация C:** [pffastconv.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-142)

  Источник: [pffastconv.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-149) · [Адаптер LMX: math.lm2:40351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40351) · [pffastconv.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-174) · [Адаптер LMX: math.lm2:40351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40351)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_8e7e537cd920f1cf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffastconv.h:174 (pffft: pffastconv_apply)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-174) · [Адаптер LMX: math.lm2:40351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40351)

- [`math\transform\pffastconv_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L40797)

  **Форма вызова [`pffastconv_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L40797):**

  ```lm2
  math\transform\pffft\pffastconv_destroy_setup(input_arg1)
  ```

  **Реализация C:** [pffastconv.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-128)

  Источник: [pffastconv.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-147) · [Адаптер LMX: math.lm2:40792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40792) · [pffastconv.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-128)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_afff1c9f7173eae8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffastconv.h:147 (pffft: pffastconv_destroy_setup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-147) · [Адаптер LMX: math.lm2:40792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40792)

- [`math\transform\pffastconv_free`](../../docs/core_catalog/bindings/math.lm2#L40777)

  **Форма вызова [`pffastconv_free`](../../docs/core_catalog/bindings/math.lm2#L40777):**

  ```lm2
  math\transform\pffft\pffastconv_free(input_arg1)
  ```

  **Реализация C:** [pffastconv.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-32)

  Источник: [pffastconv.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-177) · [Адаптер LMX: math.lm2:40773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40773) · [pffastconv.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_23848ec2258efce2).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffastconv.h:177 (pffft: pffastconv_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-177) · [Адаптер LMX: math.lm2:40773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40773)

- [`math\transform\pffastconv_malloc`](../../docs/core_catalog/bindings/math.lm2#L40826)

  обнаружить вкус compiler

  **Форма вызова [`pffastconv_malloc`](../../docs/core_catalog/bindings/math.lm2#L40826):**

  ```lm2
  math\transform\pffft\pffastconv_malloc(input_nb_bytes)
  ```

  **Реализация C:** [pffastconv.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-27)

  Источник: [pffastconv.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-18) · [pffastconv.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-176) · [Адаптер LMX: math.lm2:40820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40820)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_096bbfdadcade5ba).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffastconv.h:176 (pffft: pffastconv_malloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-176) · [Адаптер LMX: math.lm2:40820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40820)

- [`math\transform\pffastconv_new_setup`](../../docs/core_catalog/bindings/math.lm2#L40274)

  подготовьтесь к выполнению быстрой свертки 'filterLen' с входными данными 'blockLen'. Выходные данные 'blockLen' могут быть больше, чтобы обеспечить быструю свертку.

  **Форма вызова [`pffastconv_new_setup`](../../docs/core_catalog/bindings/math.lm2#L40274):**

  ```lm2
  math\transform\pffft\pffastconv_new_setup(input_filterCoeffs input_filterLen input_blockLen input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  'flags' — это bitmask над перечислением 'pffastconv_flags_t'.

  structure PFFASTCONV_Setup не может использоваться несколькими фильтрами или параллельными thread.

  </details>

  **Реализация C:** [pffastconv.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-57)

  Источник: [pffastconv.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-136) · [Адаптер LMX: math.lm2:40258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40258) · [pffastconv.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-145) · [Адаптер LMX: math.lm2:40258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40258)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_0a335932014b1ae5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffastconv.h:145 (pffft: pffastconv_new_setup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-145) · [Адаптер LMX: math.lm2:40258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40258)

- [`math\transform\pffastconv_simd_size`](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_9c5dbab43042a659)

  верните 4 или 1, была ли включена поддержка инструкций SSE/Altivec при сборке pffft.c

  **Форма вызова `pffastconv_simd_size`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [pffastconv.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-37)

  Источник: [pffastconv.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-179) · [Описание LMX: numeric_extra_pffft.lmx:49](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=ru#line-49) · [pffastconv.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-180) · [Описание LMX: numeric_extra_pffft.lmx:49](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_9c5dbab43042a659).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffastconv.h:180 (pffft: pffastconv_simd_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-180) · [Описание LMX: numeric_extra_pffft.lmx:49](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=ru#line-49)

- [`math\transform\pffft_aligned_free`](../../docs/core_catalog/bindings/math.lm2#L40782)

  **Форма вызова [`pffft_aligned_free`](../../docs/core_catalog/bindings/math.lm2#L40782):**

  ```lm2
  math\transform\pffft\pffft_aligned_free(input_arg1)
  ```

  **Реализация C:** [pffft_common.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-48)

  Источник: [pffft.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-320) · [Адаптер LMX: math.lm2:40773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40773) · [pffft_common.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-48)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_625135b660c577ff).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:320 (pffft: pffft_aligned_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-320) · [Адаптер LMX: math.lm2:40773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40773)

- [`math\transform\pffft_aligned_malloc`](../../docs/core_catalog/bindings/math.lm2#L40833)

  buffer float должны иметь правильное alignment (граница byte 16 на Intel и PowerPC). Эту function можно использовать для получения таких правильно выровненных buffer.

  **Форма вызова [`pffft_aligned_malloc`](../../docs/core_catalog/bindings/math.lm2#L40833):**

  ```lm2
  math\transform\pffft\pffft_aligned_malloc(input_nb_bytes)
  ```

  **Реализация C:** [pffft_common.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-47)

  Источник: [pffft.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-314) · [Адаптер LMX: math.lm2:40820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40820) · [pffft.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-319) · [Адаптер LMX: math.lm2:40820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40820)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_3c43fd9c8cec40c2).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:319 (pffft: pffft_aligned_malloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-319) · [Адаптер LMX: math.lm2:40820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40820)

- [`math\transform\pffft_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L40815)

  **Форма вызова [`pffft_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L40815):**

  ```lm2
  math\transform\pffft\pffft_destroy_setup(input_arg1)
  ```

  **Реализация в заголовке:** [pffft_priv_impl.h:2200 (FUNC_DESTROY)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2200) · [Адаптер LMX: math.lm2:40811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40811)

  Источник: [pffft.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-135) · [Адаптер LMX: math.lm2:40811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40811)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_bb07286e208ce8a1).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:135 (pffft: pffft_destroy_setup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-135) · [Адаптер LMX: math.lm2:40811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40811)

- [`math\transform\pffft_is_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40235)

  простой помощник для определения степени 2 - возвращает bool

  **Форма вызова [`pffft_is_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40235):**

  ```lm2
  math\transform\pffft\pffft_is_power_of_two(input_N)
  ```

  <a id="worked-capi_188a6ab40bb54de2"></a>
  **Пример на LMX · `pffft_is_power_of_two`**

  Проверим, является ли длина блока 768 степенью двойки.

  ```lm2
  BlockLength:
      return: int
      run:
          int: samples := 768
          return: math\transform\pffft\pffft_is_power_of_two(samples)
  ```

  Результат равен 0. Число 768 лежит между 512 и 1024.

  **Реализация C:** [pffft_common.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-50)

  Источник: [pffft.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-299) · [Адаптер LMX: math.lm2:40229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40229) · [pffft.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-300) · [Адаптер LMX: math.lm2:40229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40229)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_188a6ab40bb54de2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:300 (pffft: pffft_is_power_of_two)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-300) · [Адаптер LMX: math.lm2:40229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40229)

- [`math\transform\pffft_is_valid_size`](../../docs/core_catalog/bindings/math.lm2#L40288)

  простой помощник для определения допустимого размера N - факторизуется в pffft_min_fft_size() с коэффициентами 2, 3, 5 , возвращает bool

  **Форма вызова [`pffft_is_valid_size`](../../docs/core_catalog/bindings/math.lm2#L40288):**

  ```lm2
  math\transform\pffft\pffft_is_valid_size(input_N input_cplx)
  ```

  **Реализация в заголовке:** [pffft_priv_impl.h:91 (FUNC_IS_VALID_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-91) · [Адаптер LMX: math.lm2:40279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40279)

  Источник: [pffft.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-302) · [Адаптер LMX: math.lm2:40279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40279) · [pffft.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-306) · [Адаптер LMX: math.lm2:40279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40279)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_a3e174b4f11c18dc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:306 (pffft: pffft_is_valid_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-306) · [Адаптер LMX: math.lm2:40279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40279)

- [`math\transform\pffft_min_fft_size`](../../docs/core_catalog/bindings/math.lm2#L40762)

  простой помощник для получения минимально возможного размера FFT

  **Форма вызова [`pffft_min_fft_size`](../../docs/core_catalog/bindings/math.lm2#L40762):**

  ```lm2
  math\transform\pffft\pffft_min_fft_size(input_transform)
  ```

  <a id="worked-capi_9e60a93b1dd3493c"></a>
  **Пример на LMX · `pffft_min_fft_size`**

  Сравним результат `pffft_min_fft_size` с порогом 16, включая саму границу.

  ```lm2
  int: measured := math\transform\pffft\pffft_min_fft_size(transform)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация в заголовке:** [pffft_priv_impl.h:78 (FUNC_MIN_FFT_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:40756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40756)

  Источник: [pffft.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-291) · [Адаптер LMX: math.lm2:40756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40756) · [pffft.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-292) · [Адаптер LMX: math.lm2:40756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40756)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_9e60a93b1dd3493c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:292 (pffft: pffft_min_fft_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-292) · [Адаптер LMX: math.lm2:40756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40756)

- [`math\transform\pffft_nearest_transform_size`](../../docs/core_catalog/bindings/math.lm2#L40337)

  определить ближайший действительный размер преобразования (путем грубой силы) - факторизуется в pffft_min_fft_size() с коэффициентами 2, 3, 5.

  **Форма вызова [`pffft_nearest_transform_size`](../../docs/core_catalog/bindings/math.lm2#L40337):**

  ```lm2
  math\transform\pffft\pffft_nearest_transform_size(input_N input_cplx input_higher)
  ```

  **Реализация в заголовке:** [pffft_priv_impl.h:100 (FUNC_NEAREST_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-100) · [Адаптер LMX: math.lm2:40326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40326)

  Источник: [pffft.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-308) · [Адаптер LMX: math.lm2:40326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40326) · [pffft.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-312) · [Адаптер LMX: math.lm2:40326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40326)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_f1cd2a169f04671b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:312 (pffft: pffft_nearest_transform_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-312) · [Адаптер LMX: math.lm2:40326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40326)

- [`math\transform\pffft_new_setup`](../../docs/core_catalog/bindings/math.lm2#L40321)

  подготовьтесь к выполнению преобразований размера N — возвращаемая structure PFFFT_Setup доступна read-only, поэтому ее можно безопасно использовать несколькими параллельными thread.

  **Форма вызова [`pffft_new_setup`](../../docs/core_catalog/bindings/math.lm2#L40321):**

  ```lm2
  math\transform\pffft\pffft_new_setup(input_N input_transform)
  ```

  **Реализация в заголовке:** [pffft_priv_impl.h:2147 (FUNC_NEW_SETUP)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2147) · [Адаптер LMX: math.lm2:40312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40312)

  Источник: [pffft.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-129) · [Адаптер LMX: math.lm2:40312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40312) · [pffft.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-134) · [Адаптер LMX: math.lm2:40312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40312)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_c3302ee56493b5a8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:134 (pffft: pffft_new_setup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-134) · [Адаптер LMX: math.lm2:40312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40312)

- [`math\transform\pffft_next_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40241)

  простой помощник для определения следующей степени 2 - без неточных/округлений операций с плавающей запятой

  **Форма вызова [`pffft_next_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40241):**

  ```lm2
  math\transform\pffft\pffft_next_power_of_two(input_N)
  ```

  **Реализация C:** [pffft_common.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-49)

  Источник: [pffft.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-294) · [Адаптер LMX: math.lm2:40229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40229) · [pffft.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-297) · [Адаптер LMX: math.lm2:40229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40229)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_59749e9a3e6b7a49).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:297 (pffft: pffft_next_power_of_two)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-297) · [Адаптер LMX: math.lm2:40229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40229)

- [`math\transform\pffft_simd_arch`](../../docs/core_catalog/bindings/math.lm2#L40722)

  идентификатор возвращаемой string используемой архитектуры (SSE/NEON/Altivec/..)

  **Форма вызова [`pffft_simd_arch`](../../docs/core_catalog/bindings/math.lm2#L40722):**

  ```lm2
  math\transform\pffft\pffft_simd_arch()
  ```

  **Реализация в заголовке:** [pffft_priv_impl.h:116 (FUNC_SIMD_ARCH)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-116) · [Адаптер LMX: math.lm2:40716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40716)

  Источник: [pffft.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-285) · [Адаптер LMX: math.lm2:40716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40716) · [pffft.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-286) · [Адаптер LMX: math.lm2:40716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40716)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_ac88ada43f30995a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:286 (pffft: pffft_simd_arch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-286) · [Адаптер LMX: math.lm2:40716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40716)

- [`math\transform\pffft_simd_size`](../../docs/core_catalog/bindings/math.lm2#L40731)

  вернуть 4 или 1, была ли включена поддержка инструкций SSE/NEON/Altivec при сборке pffft.c

  **Форма вызова [`pffft_simd_size`](../../docs/core_catalog/bindings/math.lm2#L40731):**

  ```lm2
  math\transform\pffft\pffft_simd_size()
  ```

  **Реализация в заголовке:** [pffft_priv_impl.h:76 (FUNC_SIMD_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-76) · [Адаптер LMX: math.lm2:40725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40725)

  Источник: [pffft.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-282) · [Адаптер LMX: math.lm2:40725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40725) · [pffft.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-283) · [Адаптер LMX: math.lm2:40725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40725)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_e894367463387d6e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:283 (pffft: pffft_simd_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-283) · [Адаптер LMX: math.lm2:40725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40725)

- [`math\transform\pffft_transform`](../../docs/core_catalog/bindings/math.lm2#L40699)

  Выполните преобразование Фурье. Данные z-домена сохраняются в наиболее эффективном порядке для их обратного преобразования или использования для свертки. Если вам нужно отсортировать его содержимое способом "usual", то есть как array чередующихся комплексных чисел, либо используйте pffft_transform_ordered , либо вызовите pffft_zreorder после прямого БПФ и перед обратным БПФ.

  **Форма вызова [`pffft_transform`](../../docs/core_catalog/bindings/math.lm2#L40699):**

  ```lm2
  math\transform\pffft\pffft_transform(input_setup input_input input_output input_work input_direction)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Преобразования не масштабируются: PFFFT_BACKWARD(PFFFT_FORWARD(x)) = N*x.
  Обычно вам потребуется масштабировать обратное преобразование на 1/N.

  pointer 'work' должен указывать на область из N (2*N для комплексного fft) чисел с плавающей запятой, правильно выровненных. Если 'work' — это NULL, то вместо этого будет использоваться stack (вероятно, это лучшая стратегия для небольших FFTs, скажем, для N < 16384). thread обычно имеют небольшой stack, поэтому не хватает memory, что обычно приводит к сбою!
  В этом случае используйте heap с pffft_aligned_malloc().

  Для реального прямого преобразования (PFFFT_REAL | PFFFT_FORWARD)  с реальным входом и длиной входа (= преобразования) N выходной array представляет собой комплекс 'mostly':
  index k в 1 .. N/2 -1   соответствует частоте k * Samplerate / N index k == 0 является особым случаем:
  часть real() содержит результат для частоты DC 0, часть imag() содержит результат для частоты Найквиста Samplerate/2. Как частота 0, так и компоненты половинной частоты, которые являются действительными, собраны в первой записи как F(0)+i*F(N/2).

  При размере выходных комплексных значений N/2 (=N действительных/изображенных значений) очевидно, что результат для отрицательных частот не выводится, что является причиной симметрии.

  input и output могут ссылаться на одну область memory (alias).

  </details>

  **Реализация в заголовке:** [pffft_priv_impl.h:3026 (FUNC_TRANSFORM_UNORDRD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-3026) · [Адаптер LMX: math.lm2:40681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40681)

  Источник: [pffft.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-136) · [Адаптер LMX: math.lm2:40681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40681) · [pffft.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-169) · [Адаптер LMX: math.lm2:40681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40681)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_33ae0ce19380a7d3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:169 (pffft: pffft_transform)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-169) · [Адаптер LMX: math.lm2:40681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40681)

- [`math\transform\pffft_transform_ordered`](../../docs/core_catalog/bindings/math.lm2#L40712)

  Аналогично pffft_transform, но обеспечивает правильный порядок вывода (чередующиеся комплексные числа). Это похоже на вызов pffft_transform, а затем pffft_zreorder.

  **Форма вызова [`pffft_transform_ordered`](../../docs/core_catalog/bindings/math.lm2#L40712):**

  ```lm2
  math\transform\pffft\pffft_transform_ordered(input_setup input_input input_output input_work input_direction)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ввод и вывод могут иметь псевдонимы.

  </details>

  **Реализация в заголовке:** [pffft_priv_impl.h:3030 (FUNC_TRANSFORM_ORDERED)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-3030) · [Адаптер LMX: math.lm2:40681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40681)

  Источник: [pffft.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-171) · [Адаптер LMX: math.lm2:40681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40681) · [pffft.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-178) · [Адаптер LMX: math.lm2:40681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40681)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_b49ad375cea68ddd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:178 (pffft: pffft_transform_ordered)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-178) · [Адаптер LMX: math.lm2:40681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40681)

  <a id="scenario-more_science_real_fft_roundtrip"></a>
  **Постоянный сигнал и обратное БПФ**

  Преобразуем 32 вещественных отсчёта, каждый равен 1. В упорядоченном спектре PFFFT первый элемент хранит постоянную составляющую, второй — частоту Найквиста.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/numeric_extra_pffft.lm2"

  RealFftRoundtrip:
      return: int
      run:
          @math\transform\pffft\PFFFT_Setup: plan := math\transform\pffft_new_setup(32 PffftNative\realTransform())
          @float: input := math\transform\pffft_aligned_malloc(32 * sizeof(float))
          @float: spectrum := math\transform\pffft_aligned_malloc(32 * sizeof(float))
          @float: output := math\transform\pffft_aligned_malloc(32 * sizeof(float))
          Standard\assert(plan != 0 && input != 0 && spectrum != 0 && output != 0)
          int: i := 0
          while: i < 32
              input[i] := 1
              i := i + 1
          math\transform\pffft_transform_ordered(plan input spectrum 0 PffftNative\forward())
          Standard\assert(math\fabsf(spectrum[0] - 32) < 1e-5)
          i := 1
          while: i < 32
              Standard\assert(math\fabsf(spectrum[i]) < 1e-5)
              i := i + 1
          math\transform\pffft_transform_ordered(plan spectrum output 0 PffftNative\backward())
          i := 0
          while: i < 32
              Standard\assert(math\fabsf(output[i] / 32 - 1) < 1e-5)
              i := i + 1
          math\transform\pffft_aligned_free(output)
          math\transform\pffft_aligned_free(spectrum)
          math\transform\pffft_aligned_free(input)
          math\transform\pffft_destroy_setup(plan)
          Standard\puts("DC = 32; inverse / 32 restores 32 unit samples")
          return: 0
  ```

  Постоянная составляющая равна 32, остальные коэффициенты — нулю. Обратное преобразование делим на 32 и получаем исходные единицы с допуском 10⁻⁵.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_real_fft_roundtrip.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_real_fft_roundtrip.lm3&lang=ru&ref=main#line-1)

- [`math\transform\pffft_zconvert_zp`](../../docs/core_catalog/bindings/math.lm2#L40657)

  Преобразование неупорядоченного результата прямого преобразования PFFFT_REAL (выдаваемого pffft_transform(.., PFFFT_FORWARD))  в форму "zero-phase": мнимые векторные полосы обнуляются, реальные полосы умножаются на 'scaling' и нормализуются на 1/N. Полезно для линейно-фазовых фильтров FIR, Импульсная характеристика сосредоточена в точке t = 0 с левыми отводами, обернутыми до конца блока преобразования: их спектр не имеет мнимых компонентов. 'in' может иметь псевдоним 'out'.

  **Форма вызова [`pffft_zconvert_zp`](../../docs/core_catalog/bindings/math.lm2#L40657):**

  ```lm2
  math\transform\pffft\pffft_zconvert_zp(input_setup input_in input_out input_scaling)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При масштабировании == 1 конвейер Transform(x, FORWARD) ->
  pffft_zconvolve_zp() -> transform(.., BACKWARD) дает круговую свертку x с фильтром с единичным коэффициентом усиления.
  'scaling' задает дополнительный коэффициент усиления.

  Предостережение относительно макета: неупорядоченный макет REAL упаковывает два вещественных граничных коэффициента F(0) и F(N/2) в первые полосы первых двух векторов, где F(N/2) занимает мнимую полосу. pffft_zconvert_zp() сохраняет эту полосу (масштабированную), поэтому выходные данные не представляют собой простой спектр: умножайте его только на pffft_zconvolve_zp(), но никогда на pffft_zconvolve_scale() или pffft_zconvolve(), которые будут перекрестно умножать полосы DC и Найквиста.

  Возвращает 0 в случае успеха, ненулевое значение, если установка не была создана для PFFFT_REAL.

  </details>

  **Реализация в заголовке:** [pffft_priv_impl.h:2774 (FUNC_ZCONVERT_ZP)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2774) · [Адаптер LMX: math.lm2:40640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40640)

  Источник: [pffft.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-236) · [Адаптер LMX: math.lm2:40640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40640) · [pffft.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-261) · [Адаптер LMX: math.lm2:40640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40640)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_7a606ef8e29c59c0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:261 (pffft: pffft_zconvert_zp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-261) · [Адаптер LMX: math.lm2:40640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40640)

- [`math\transform\pffft_zconvolve`](../../docs/core_catalog/bindings/math.lm2#L40559)

  Выполните умножение частотных составляющих dft_a и dft_b и поместите результат в dft_ab, без накопления и без масштабирования. array должны были быть получены с помощью pffft_transform(.., PFFFT_FORWARD)  и *не* переупорядочены с помощью pffft_zreorder (в противном случае просто выполните операцию самостоятельно, поскольку коэффициенты dft хранятся как чередующиеся комплексные числа).

  **Форма вызова [`pffft_zconvolve`](../../docs/core_catalog/bindings/math.lm2#L40559):**

  ```lm2
  math\transform\pffft\pffft_zconvolve(input_setup input_dft_a input_dft_b input_dft_ab)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  выполняемая операция: dft_ab = dft_a * dft_b

  pointer dft_a, dft_b  и dft_ab могут иметь псевдонимы.

  </details>

  **Реализация в заголовке:** [pffft_priv_impl.h:2723 (FUNC_ZCONVOLVE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2723) · [Адаптер LMX: math.lm2:40544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40544)

  Источник: [pffft.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-222) · [Адаптер LMX: math.lm2:40544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40544) · [pffft.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-234) · [Адаптер LMX: math.lm2:40544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40544)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_db5b7a515f1cb600).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:234 (pffft: pffft_zconvolve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-234) · [Адаптер LMX: math.lm2:40544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40544)

- [`math\transform\pffft_zconvolve_accumulate`](../../docs/core_catalog/bindings/math.lm2#L40602)

  Выполните умножение частотных составляющих dft_a и dft_b и накопите их в dft_ab. array должны были быть получены с помощью pffft_transform(.., PFFFT_FORWARD)  и не должны* переупорядочиваться с помощью pffft_zreorder (в противном случае просто выполните операцию самостоятельно, поскольку коэффициенты dft хранятся в виде чередующихся комплексных чисел).

  **Форма вызова [`pffft_zconvolve_accumulate`](../../docs/core_catalog/bindings/math.lm2#L40602):**

  ```lm2
  math\transform\pffft\pffft_zconvolve_accumulate(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  выполняемая операция: dft_ab += (dft_a * fdt_b)*масштабирование

  pointer dft_a, dft_b  и dft_ab могут иметь псевдонимы.

  </details>

  **Реализация в заголовке:** [pffft_priv_impl.h:2619 (FUNC_ZCONVOLVE_ACCUMULATE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2619) · [Адаптер LMX: math.lm2:40585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40585)

  Источник: [pffft.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-194) · [Адаптер LMX: math.lm2:40585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40585) · [pffft.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-206) · [Адаптер LMX: math.lm2:40585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40585)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_b4aee48f806e89dc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:206 (pffft: pffft_zconvolve_accumulate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-206) · [Адаптер LMX: math.lm2:40585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40585)

- [`math\transform\pffft_zconvolve_no_accu`](../../docs/core_catalog/bindings/math.lm2#L40635)

  устаревший синоним для pffft_zconvolve_scale()

  **Форма вызова [`pffft_zconvolve_no_accu`](../../docs/core_catalog/bindings/math.lm2#L40635):**

  ```lm2
  math\transform\pffft\pffft_zconvolve_no_accu(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устаревший синоним для pffft_zconvolve_scale() — сохранен для совместимости с ABI.

  </details>

  **Реализация C:** [pffft.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft.c&lang=ru#line-140)

  Источник: [pffft.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft.c&lang=ru#line-139) · [pffft.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-277) · [Адаптер LMX: math.lm2:40620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40620)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_0e75a16e23f8f315).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:280 (pffft: pffft_zconvolve_no_accu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-280) · [Адаптер LMX: math.lm2:40620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40620)

- [`math\transform\pffft_zconvolve_scale`](../../docs/core_catalog/bindings/math.lm2#L40616)

  Выполните умножение частотных составляющих dft_a и dft_b и поместите результат в dft_ab. array должны были быть получены с помощью pffft_transform(.., PFFFT_FORWARD)  и не должны* переупорядочиваться с помощью pffft_zreorder (в противном случае просто выполните операцию самостоятельно, поскольку коэффициенты dft хранятся в виде чередующихся комплексных чисел).

  **Форма вызова [`pffft_zconvolve_scale`](../../docs/core_catalog/bindings/math.lm2#L40616):**

  ```lm2
  math\transform\pffft\pffft_zconvolve_scale(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  выполняемая операция: dft_ab = (dft_a * fdt_b)*масштабирование

  pointer dft_a, dft_b  и dft_ab могут иметь псевдонимы.

  </details>

  **Реализация в заголовке:** [pffft_priv_impl.h:2671 (FUNC_ZCONVOLVE_SCALE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2671) · [Адаптер LMX: math.lm2:40585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40585)

  Источник: [pffft.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-208) · [Адаптер LMX: math.lm2:40585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40585) · [pffft.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-220) · [Адаптер LMX: math.lm2:40585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40585)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_9a3fe418ccbf59b2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:220 (pffft: pffft_zconvolve_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-220) · [Адаптер LMX: math.lm2:40585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40585)

- [`math\transform\pffft_zconvolve_zp`](../../docs/core_catalog/bindings/math.lm2#L40580)

  Умножение в частотной области неупорядоченного прямого спектра PFFFT_REAL dft_x со спектром фильтра нулевой фазы dft_hzp, полученным с помощью pffft_zconvert_zp(): dft_ab = dft_x * dft_hzp. . Без накопления. При преобразовании фильтра с использованием масштабирования == 1 конвейер Transform(x, FORWARD) -> zconvolve_zp() -> transform(.., BACKWARD) дает круговую свертку с единичным усилением. Все pointer могут иметь псевдонимы.

  **Форма вызова [`pffft_zconvolve_zp`](../../docs/core_catalog/bindings/math.lm2#L40580):**

  ```lm2
  math\transform\pffft\pffft_zconvolve_zp(input_setup input_dft_x input_dft_hzp input_dft_ab)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает 0 в случае успеха, ненулевое значение, если установка не была создана для PFFFT_REAL.

  </details>

  **Реализация в заголовке:** [pffft_priv_impl.h:2812 (FUNC_ZCONVOLVE_ZP)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2812) · [Адаптер LMX: math.lm2:40563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40563)

  Источник: [pffft.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-263) · [Адаптер LMX: math.lm2:40563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40563) · [pffft.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-275) · [Адаптер LMX: math.lm2:40563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40563)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_dad96c7b27d27536).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:275 (pffft: pffft_zconvolve_zp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-275) · [Адаптер LMX: math.lm2:40563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40563)

- [`math\transform\pffft_zreorder`](../../docs/core_catalog/bindings/math.lm2#L40676)

  вызовите pffft_zreorder(.., PFFFT_FORWARD)  после pffft_transform(..., PFFFT_FORWARD) , если вы хотите, чтобы частотные компоненты располагались в правильном порядке "canonical" в виде чередующихся комплексных чисел.

  **Форма вызова [`pffft_zreorder`](../../docs/core_catalog/bindings/math.lm2#L40676):**

  ```lm2
  math\transform\pffft\pffft_zreorder(input_setup input_input input_output input_direction)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  (для реальных преобразований как компоненты 0-частоты, так и компоненты половинной частоты, которые являются реальными, собираются в первой записи как F(0)+i*F(n/2+1). . Обратите внимание, что исходный fftpack действительно поместил F(n/2+1)  в конце array).

  ввод и вывод не должны иметь псевдонимов.

  </details>

  **Реализация в заголовке:** [pffft_priv_impl.h:2243 (FUNC_ZREORDER)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2243) · [Адаптер LMX: math.lm2:40662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40662)

  Источник: [pffft.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-180) · [Адаптер LMX: math.lm2:40662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40662) · [pffft.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-192) · [Адаптер LMX: math.lm2:40662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40662)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_83cd2482efaad04e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:192 (pffft: pffft_zreorder)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-192) · [Адаптер LMX: math.lm2:40662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40662)

- [`math\transform\pffftd_aligned_free`](../../docs/core_catalog/bindings/math.lm2#L40787)

  **Форма вызова [`pffftd_aligned_free`](../../docs/core_catalog/bindings/math.lm2#L40787):**

  ```lm2
  math\transform\pffft\pffftd_aligned_free(input_arg1)
  ```

  **Реализация C:** [pffft_common.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-53)

  Источник: [pffft_double.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-314) · [Адаптер LMX: math.lm2:40773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40773) · [pffft_common.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-53)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_00bd0b300b25ffa7).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:314 (pffft: pffftd_aligned_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-314) · [Адаптер LMX: math.lm2:40773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40773)

- [`math\transform\pffftd_aligned_malloc`](../../docs/core_catalog/bindings/math.lm2#L40840)

  buffer double должны иметь правильное alignment (граница byte 32 на Intel и PowerPC). Эту function можно использовать для получения таких правильно выровненных buffer.

  **Форма вызова [`pffftd_aligned_malloc`](../../docs/core_catalog/bindings/math.lm2#L40840):**

  ```lm2
  math\transform\pffft\pffftd_aligned_malloc(input_nb_bytes)
  ```

  **Реализация C:** [pffft_common.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-52)

  Источник: [pffft_double.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-307) · [Адаптер LMX: math.lm2:40820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40820) · [pffft_double.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-312) · [Адаптер LMX: math.lm2:40820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40820)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_ba4a1fea26e1dd13).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:312 (pffft: pffftd_aligned_malloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-312) · [Адаптер LMX: math.lm2:40820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40820)

- [`math\transform\pffftd_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L40806)

  **Форма вызова [`pffftd_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L40806):**

  ```lm2
  math\transform\pffft\pffftd_destroy_setup(input_arg1)
  ```

  **Реализация в заголовке:** [pffft_priv_impl.h:2200 (FUNC_DESTROY)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2200) · [Адаптер LMX: math.lm2:40802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40802)

  Источник: [pffft_double.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-140) · [Адаптер LMX: math.lm2:40802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40802)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_111168c5ab8ee2d3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:140 (pffft: pffftd_destroy_setup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-140) · [Адаптер LMX: math.lm2:40802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40802)

- [`math\transform\pffftd_is_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40247)

  простой помощник для определения степени 2 - возвращает bool

  **Форма вызова [`pffftd_is_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40247):**

  ```lm2
  math\transform\pffft\pffftd_is_power_of_two(input_N)
  ```

  **Реализация C:** [pffft_common.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-55)

  Источник: [pffft_double.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-303) · [Адаптер LMX: math.lm2:40229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40229) · [pffft_double.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-304) · [Адаптер LMX: math.lm2:40229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40229)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_a99734d03a6e4910).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:304 (pffft: pffftd_is_power_of_two)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-304) · [Адаптер LMX: math.lm2:40229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40229)

- [`math\transform\pffftd_is_valid_size`](../../docs/core_catalog/bindings/math.lm2#L40295)

  простой помощник для определения допустимого размера N - факторизуется в pffft_min_fft_size() с коэффициентами 2, 3, 5

  **Форма вызова [`pffftd_is_valid_size`](../../docs/core_catalog/bindings/math.lm2#L40295):**

  ```lm2
  math\transform\pffft\pffftd_is_valid_size(input_N input_cplx)
  ```

  **Реализация в заголовке:** [pffft_priv_impl.h:91 (FUNC_IS_VALID_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-91) · [Адаптер LMX: math.lm2:40279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40279)

  Источник: [pffft_double.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-283) · [Адаптер LMX: math.lm2:40279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40279) · [pffft_double.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-286) · [Адаптер LMX: math.lm2:40279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40279)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_4829caf128e34c20).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:286 (pffft: pffftd_is_valid_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-286) · [Адаптер LMX: math.lm2:40279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40279)

- [`math\transform\pffftd_min_fft_size`](../../docs/core_catalog/bindings/math.lm2#L40768)

  простой помощник для получения минимально возможного размера FFT

  **Форма вызова [`pffftd_min_fft_size`](../../docs/core_catalog/bindings/math.lm2#L40768):**

  ```lm2
  math\transform\pffft\pffftd_min_fft_size(input_transform)
  ```

  **Реализация в заголовке:** [pffft_priv_impl.h:78 (FUNC_MIN_FFT_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:40756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40756)

  Источник: [pffft_double.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-280) · [Адаптер LMX: math.lm2:40756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40756) · [pffft_double.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-281) · [Адаптер LMX: math.lm2:40756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40756)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_cf0de83186bac8aa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:281 (pffft: pffftd_min_fft_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-281) · [Адаптер LMX: math.lm2:40756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40756)

- [`math\transform\pffftd_nearest_transform_size`](../../docs/core_catalog/bindings/math.lm2#L40346)

  определить ближайший действительный размер преобразования (путем грубой силы) - факторизуется в pffft_min_fft_size() с коэффициентами 2, 3, 5.

  **Форма вызова [`pffftd_nearest_transform_size`](../../docs/core_catalog/bindings/math.lm2#L40346):**

  ```lm2
  math\transform\pffft\pffftd_nearest_transform_size(input_N input_cplx input_higher)
  ```

  **Реализация в заголовке:** [pffft_priv_impl.h:100 (FUNC_NEAREST_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-100) · [Адаптер LMX: math.lm2:40326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40326)

  Источник: [pffft_double.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-288) · [Адаптер LMX: math.lm2:40326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40326) · [pffft_double.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-292) · [Адаптер LMX: math.lm2:40326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40326)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_584b5da861efd983).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:292 (pffft: pffftd_nearest_transform_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-292) · [Адаптер LMX: math.lm2:40326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40326)

- [`math\transform\pffftd_new_setup`](../../docs/core_catalog/bindings/math.lm2#L40308)

  подготовьтесь к выполнению преобразований размера N — возвращаемая structure PFFFTD_Setup доступна read-only, поэтому ее можно безопасно использовать несколькими параллельными thread.

  **Форма вызова [`pffftd_new_setup`](../../docs/core_catalog/bindings/math.lm2#L40308):**

  ```lm2
  math\transform\pffft\pffftd_new_setup(input_N input_transform)
  ```

  **Реализация в заголовке:** [pffft_priv_impl.h:2147 (FUNC_NEW_SETUP)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2147) · [Адаптер LMX: math.lm2:40299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40299)

  Источник: [pffft_double.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-134) · [Адаптер LMX: math.lm2:40299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40299) · [pffft_double.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-139) · [Адаптер LMX: math.lm2:40299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40299)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_ea58aafe997c0eef).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:139 (pffft: pffftd_new_setup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-139) · [Адаптер LMX: math.lm2:40299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40299)

- [`math\transform\pffftd_next_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40253)

  простой помощник для определения следующей степени 2 - без неточных/округлений операций с плавающей запятой

  **Форма вызова [`pffftd_next_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40253):**

  ```lm2
  math\transform\pffft\pffftd_next_power_of_two(input_N)
  ```

  <a id="worked-capi_7485ae620a95019d"></a>
  **Пример на LMX · `pffftd_next_power_of_two`**

  Найдём ближайшую сверху степень двойки для блока из 1000 отсчётов.

  ```lm2
  TransformLength:
      return: int
      run:
          int: samples := 1000
          return: math\transform\pffft\pffftd_next_power_of_two(samples)
  ```

  Получаем 1024. Для дополнения блока нужно 24 нуля.

  **Реализация C:** [pffft_common.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-54)

  Источник: [pffft_double.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-297) · [Адаптер LMX: math.lm2:40229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40229) · [pffft_double.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-300) · [Адаптер LMX: math.lm2:40229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40229)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_7485ae620a95019d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:300 (pffft: pffftd_next_power_of_two)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-300) · [Адаптер LMX: math.lm2:40229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40229)

- [`math\transform\pffftd_simd_arch`](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_781b5fb639d7cc5f)

  идентификатор возвращаемой string используемой архитектуры (AVX/..)

  **Форма вызова `pffftd_simd_arch`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация в заголовке:** [pffft_priv_impl.h:116 (FUNC_SIMD_ARCH)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-116) · [Описание LMX: numeric_extra_pffft.lmx:79](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=ru#line-79)

  Источник: [pffft_double.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-277) · [Описание LMX: numeric_extra_pffft.lmx:79](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=ru#line-79) · [pffft_double.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-278) · [Описание LMX: numeric_extra_pffft.lmx:79](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_781b5fb639d7cc5f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:278 (pffft: pffftd_simd_arch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-278) · [Описание LMX: numeric_extra_pffft.lmx:79](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=ru#line-79)

- [`math\transform\pffftd_simd_size`](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_08308df63450de47)

  вернуть 4 или 1, была ли включена поддержка инструкций AVX при сборке pffft-double.c

  **Форма вызова `pffftd_simd_size`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация в заголовке:** [pffft_priv_impl.h:76 (FUNC_SIMD_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-76) · [Описание LMX: numeric_extra_pffft.lmx:80](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=ru#line-80)

  Источник: [pffft_double.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-274) · [Описание LMX: numeric_extra_pffft.lmx:80](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=ru#line-80) · [pffft_double.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-275) · [Описание LMX: numeric_extra_pffft.lmx:80](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=ru#line-80)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_08308df63450de47).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:275 (pffft: pffftd_simd_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-275) · [Описание LMX: numeric_extra_pffft.lmx:80](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=ru#line-80)

- [`math\transform\pffftd_transform`](../../docs/core_catalog/bindings/math.lm2#L40526)

  Выполните преобразование Фурье. Данные z-домена сохраняются в наиболее эффективном порядке для их обратного преобразования или использования для свертки. Если вам нужно отсортировать его содержимое способом "usual", то есть как array чередующихся комплексных чисел, либо используйте pffft_transform_ordered , либо вызовите pffft_zreorder после прямого БПФ и перед обратным БПФ.

  **Форма вызова [`pffftd_transform`](../../docs/core_catalog/bindings/math.lm2#L40526):**

  ```lm2
  math\transform\pffft\pffftd_transform(input_setup input_input input_output input_work input_direction)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Преобразования не масштабируются: PFFFT_BACKWARD(PFFFT_FORWARD(x)) = N*x.
  Обычно вам потребуется масштабировать обратное преобразование на 1/N.

  pointer 'work' должен указывать на область из N (2*N для комплексного fft) двойных значений, правильно выровненных. Если 'work' — это NULL, то вместо этого будет использоваться stack (вероятно, это лучшая стратегия для небольших FFT, скажем, для N < 16384). thread обычно имеют небольшой stack, поэтому не хватает memory, что обычно приводит к сбою!
  В этом случае используйте heap с pffft_aligned_malloc().

  ввод и вывод могут иметь псевдонимы.

  </details>

  **Реализация в заголовке:** [pffft_priv_impl.h:3026 (FUNC_TRANSFORM_UNORDRD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-3026) · [Адаптер LMX: math.lm2:40508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40508)

  Источник: [pffft_double.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-141) · [Адаптер LMX: math.lm2:40508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40508) · [pffft_double.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-161) · [Адаптер LMX: math.lm2:40508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40508)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_5362253430a56a22).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:161 (pffft: pffftd_transform)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-161) · [Адаптер LMX: math.lm2:40508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40508)

- [`math\transform\pffftd_transform_ordered`](../../docs/core_catalog/bindings/math.lm2#L40539)

  Аналогично pffft_transform, но обеспечивает правильный порядок вывода (чередующиеся комплексные числа). Это похоже на вызов pffft_transform, а затем pffft_zreorder.

  **Форма вызова [`pffftd_transform_ordered`](../../docs/core_catalog/bindings/math.lm2#L40539):**

  ```lm2
  math\transform\pffft\pffftd_transform_ordered(input_setup input_input input_output input_work input_direction)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ввод и вывод могут иметь псевдонимы.

  </details>

  **Реализация в заголовке:** [pffft_priv_impl.h:3030 (FUNC_TRANSFORM_ORDERED)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-3030) · [Адаптер LMX: math.lm2:40508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40508)

  Источник: [pffft_double.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-163) · [Адаптер LMX: math.lm2:40508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40508) · [pffft_double.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-170) · [Адаптер LMX: math.lm2:40508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40508)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_a8d6ae5f8030bab3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:170 (pffft: pffftd_transform_ordered)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-170) · [Адаптер LMX: math.lm2:40508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40508)

- [`math\transform\pffftd_zconvert_zp`](../../docs/core_catalog/bindings/math.lm2#L40484)

  Преобразование неупорядоченного результата прямого преобразования PFFFT_REAL (выдаваемого pffftd_transform(.., PFFFT_FORWARD))  в форму "zero-phase": мнимые векторные полосы обнуляются, реальные полосы умножаются на 'scaling' и нормализуются на 1/N. Полезно для линейно-фазовых фильтров FIR, Импульсная характеристика сосредоточена в точке t = 0 с левыми отводами, обернутыми до конца блока преобразования: их спектр не имеет мнимых компонентов. 'in' может иметь псевдоним 'out'.

  **Форма вызова [`pffftd_zconvert_zp`](../../docs/core_catalog/bindings/math.lm2#L40484):**

  ```lm2
  math\transform\pffft\pffftd_zconvert_zp(input_setup input_in input_out input_scaling)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При масштабировании == 1 конвейер pffftd_transform(x, FORWARD) ->
  pffftd_zconvolve_zp() -> pffftd_transform(.., BACKWARD)  обеспечивает круговую свертку x с фильтром с единичным коэффициентом усиления.
  'scaling' задает дополнительный коэффициент усиления.

  Предостережение относительно макета: неупорядоченный макет REAL упаковывает два действительных граничных коэффициента F(0) и F(N/2) в первые полосы первых двух векторов, где F(N/2) занимает мнимую полосу. pffftd_zconvert_zp() сохраняет эту полосу (масштабируется), поэтому выходные данные
  не является простым спектром: умножайте его только с помощью pffftd_zconvolve_zp(), но никогда с pffftd_zconvolve_scale() или pffftd_zconvolve(), что приведет к перекрестному умножению полос DC и Найквиста.

  Возвращает 0 в случае успеха, ненулевое значение, если установка не была создана для PFFFT_REAL.

  </details>

  **Реализация в заголовке:** [pffft_priv_impl.h:2774 (FUNC_ZCONVERT_ZP)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2774) · [Адаптер LMX: math.lm2:40467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40467)

  Источник: [pffft_double.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-228) · [Адаптер LMX: math.lm2:40467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40467) · [pffft_double.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-253) · [Адаптер LMX: math.lm2:40467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40467)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_cfd896b40ad5fd76).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:253 (pffft: pffftd_zconvert_zp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-253) · [Адаптер LMX: math.lm2:40467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40467)

- [`math\transform\pffftd_zconvolve`](../../docs/core_catalog/bindings/math.lm2#L40386)

  Выполните умножение частотных составляющих dft_a и dft_b и поместите результат в dft_ab, без накопления и без масштабирования. array должны были быть получены с помощью pffft_transform(.., PFFFT_FORWARD)  и *не* переупорядочены с помощью pffft_zreorder (в противном случае просто выполните операцию самостоятельно, поскольку коэффициенты dft хранятся как чередующиеся комплексные числа).

  **Форма вызова [`pffftd_zconvolve`](../../docs/core_catalog/bindings/math.lm2#L40386):**

  ```lm2
  math\transform\pffft\pffftd_zconvolve(input_setup input_dft_a input_dft_b input_dft_ab)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  выполняемая операция: dft_ab = dft_a * dft_b

  pointer dft_a, dft_b  и dft_ab могут иметь псевдонимы.

  </details>

  **Реализация в заголовке:** [pffft_priv_impl.h:2723 (FUNC_ZCONVOLVE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2723) · [Адаптер LMX: math.lm2:40371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40371)

  Источник: [pffft_double.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-214) · [Адаптер LMX: math.lm2:40371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40371) · [pffft_double.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-226) · [Адаптер LMX: math.lm2:40371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40371)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_5da5784b4b91239c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:226 (pffft: pffftd_zconvolve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-226) · [Адаптер LMX: math.lm2:40371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40371)

- [`math\transform\pffftd_zconvolve_accumulate`](../../docs/core_catalog/bindings/math.lm2#L40429)

  Выполните умножение частотных составляющих dft_a и dft_b и накопите их в dft_ab. array должны были быть получены с помощью pffft_transform(.., PFFFT_FORWARD)  и не должны* переупорядочиваться с помощью pffft_zreorder (в противном случае просто выполните операцию самостоятельно, поскольку коэффициенты dft хранятся в виде чередующихся комплексных чисел).

  **Форма вызова [`pffftd_zconvolve_accumulate`](../../docs/core_catalog/bindings/math.lm2#L40429):**

  ```lm2
  math\transform\pffft\pffftd_zconvolve_accumulate(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  выполняемая операция: dft_ab += (dft_a * fdt_b)*масштабирование

  pointer dft_a, dft_b  и dft_ab могут иметь псевдонимы.

  </details>

  **Реализация в заголовке:** [pffft_priv_impl.h:2619 (FUNC_ZCONVOLVE_ACCUMULATE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2619) · [Адаптер LMX: math.lm2:40412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40412)

  Источник: [pffft_double.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-186) · [Адаптер LMX: math.lm2:40412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40412) · [pffft_double.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-198) · [Адаптер LMX: math.lm2:40412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40412)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_d6952572548f3dd4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:198 (pffft: pffftd_zconvolve_accumulate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-198) · [Адаптер LMX: math.lm2:40412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40412)

- [`math\transform\pffftd_zconvolve_no_accu`](../../docs/core_catalog/bindings/math.lm2#L40462)

  устаревший синоним для pffftd_zconvolve_scale()

  **Форма вызова [`pffftd_zconvolve_no_accu`](../../docs/core_catalog/bindings/math.lm2#L40462):**

  ```lm2
  math\transform\pffft\pffftd_zconvolve_no_accu(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устаревший синоним для pffftd_zconvolve_scale() — сохранен для совместимости с ABI.

  </details>

  **Реализация C:** [pffft_double.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_double.c&lang=ru#line-151)

  Источник: [pffft_double.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_double.c&lang=ru#line-150) · [pffft_double.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-269) · [Адаптер LMX: math.lm2:40447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40447)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_cf0edb3ec8e6e267).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:272 (pffft: pffftd_zconvolve_no_accu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-272) · [Адаптер LMX: math.lm2:40447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40447)

- [`math\transform\pffftd_zconvolve_scale`](../../docs/core_catalog/bindings/math.lm2#L40443)

  Выполните умножение частотных составляющих dft_a и dft_b и поместите результат в dft_ab. array должны были быть получены с помощью pffft_transform(.., PFFFT_FORWARD)  и не должны* переупорядочиваться с помощью pffft_zreorder (в противном случае просто выполните операцию самостоятельно, поскольку коэффициенты dft хранятся в виде чередующихся комплексных чисел).

  **Форма вызова [`pffftd_zconvolve_scale`](../../docs/core_catalog/bindings/math.lm2#L40443):**

  ```lm2
  math\transform\pffft\pffftd_zconvolve_scale(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  выполняемая операция: dft_ab = (dft_a * fdt_b)*масштабирование

  pointer dft_a, dft_b  и dft_ab могут иметь псевдонимы.

  </details>

  **Реализация в заголовке:** [pffft_priv_impl.h:2671 (FUNC_ZCONVOLVE_SCALE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2671) · [Адаптер LMX: math.lm2:40412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40412)

  Источник: [pffft_double.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-200) · [Адаптер LMX: math.lm2:40412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40412) · [pffft_double.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-212) · [Адаптер LMX: math.lm2:40412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40412)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_abc7542406b96db3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:212 (pffft: pffftd_zconvolve_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-212) · [Адаптер LMX: math.lm2:40412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40412)

- [`math\transform\pffftd_zconvolve_zp`](../../docs/core_catalog/bindings/math.lm2#L40407)

  Умножение в частотной области неупорядоченного прямого спектра PFFFT_REAL dft_x со спектром фильтра нулевой фазы dft_hzp, полученным с помощью pffftd_zconvert_zp(): dft_ab = dft_x * dft_hzp. , без накопления. При преобразовании фильтра с использованием масштабирования == 1 конвейер pffftd_transform(x, FORWARD) -> zconvolve_zp() -> pffftd_transform(.., BACKWARD)  обеспечивает круговую свертку с единичным усилением. Все pointer могут иметь псевдонимы.

  **Форма вызова [`pffftd_zconvolve_zp`](../../docs/core_catalog/bindings/math.lm2#L40407):**

  ```lm2
  math\transform\pffft\pffftd_zconvolve_zp(input_setup input_dft_x input_dft_hzp input_dft_ab)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает 0 в случае успеха, ненулевое значение, если установка не была создана для PFFFT_REAL.

  </details>

  **Реализация в заголовке:** [pffft_priv_impl.h:2812 (FUNC_ZCONVOLVE_ZP)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2812) · [Адаптер LMX: math.lm2:40390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40390)

  Источник: [pffft_double.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-255) · [Адаптер LMX: math.lm2:40390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40390) · [pffft_double.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-267) · [Адаптер LMX: math.lm2:40390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40390)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_a1632329012c18dc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:267 (pffft: pffftd_zconvolve_zp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-267) · [Адаптер LMX: math.lm2:40390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40390)

- [`math\transform\pffftd_zreorder`](../../docs/core_catalog/bindings/math.lm2#L40503)

  вызовите pffft_zreorder(.., PFFFT_FORWARD)  после pffft_transform(..., PFFFT_FORWARD) , если вы хотите, чтобы частотные компоненты располагались в правильном порядке "canonical" в виде чередующихся комплексных чисел.

  **Форма вызова [`pffftd_zreorder`](../../docs/core_catalog/bindings/math.lm2#L40503):**

  ```lm2
  math\transform\pffft\pffftd_zreorder(input_setup input_input input_output input_direction)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  (для реальных преобразований как компоненты 0-частоты, так и компоненты половинной частоты, которые являются реальными, собираются в первой записи как F(0)+i*F(n/2+1). . Обратите внимание, что исходный fftpack действительно поместил F(n/2+1)  в конце array).

  ввод и вывод не должны иметь псевдонимов.

  </details>

  **Реализация в заголовке:** [pffft_priv_impl.h:2243 (FUNC_ZREORDER)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2243) · [Адаптер LMX: math.lm2:40489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40489)

  Источник: [pffft_double.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-172) · [Адаптер LMX: math.lm2:40489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40489) · [pffft_double.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-184) · [Адаптер LMX: math.lm2:40489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40489)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_6d8f51fef65e0cd6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:184 (pffft: pffftd_zreorder)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-184) · [Адаптер LMX: math.lm2:40489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40489)

<a id="example-capi_4488a19c73e22051"></a>
### Пример на LMX · `kiss_fft_next_fast_size`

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

[`kiss_fft_next_fast_size`](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_4488a19c73e22051) · [Исходные данные](../../docs/core_catalog/bindings/base_kissfft.help.lm2#L42) · [Проверка вызова](../../docs/core_catalog/bindings/base_kissfft.help.lm2#L54)

**Практические примеры**

- [Спектры двух чередующихся каналов](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#scenario-kissfft-interleaved-channels)
- [Разностный фильтр через спектр](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#scenario-kissfft-linear-convolution)
- [Частота короткого вещественного сигнала](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#scenario-kissfft-real-tone)

<a id="example-capi_59749e9a3e6b7a49"></a>
### Пример на LMX · `pffft_next_power_of_two`

Нужно дополнить 17 отсчётов нулями до ближайшей сверху степени двойки.

```lm2
PaddingToPowerOfTwo:
    return: int
    run:
        int: samples := 17
        int: length := math\transform\pffft\pffft_next_power_of_two(samples)
        return: length - samples
```

Ближайшая длина равна 32. Значит, нужно добавить 15 нулей.

[`pffft_next_power_of_two`](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_59749e9a3e6b7a49) · [Исходные данные](../../docs/core_catalog/bindings/numeric_extra_pffft.help.lm2#L48) · [Проверка вызова](../../docs/core_catalog/bindings/numeric_extra_pffft.help.lm2#L61)

**Практические примеры**

- [Постоянный сигнал и обратное БПФ](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#scenario-more_science_real_fft_roundtrip)

<a id="purpose-wavelets"></a>
## Wavelet-преобразования

| Аргументы | Назначение и использование |
| --- | --- |
| `wt`, `object` | Подготовленный объект wavelet-преобразования с параметрами разложения. |
| `inp`, `oup`, `wavecoeff` | Входной сигнал, выход восстановленного сигнала и коэффициенты разложения. |
| `siglength`, `N`, `J` | Число отсчётов сигнала и число уровней разложения. |
| `ext`, `extension`, `dwtop` | Способ продолжения границ и вариант вычисления DWT. |
| `dt`, `s0`, `dj` | Шаг исходного сигнала, начальный масштаб и шаг по масштабам CWT. |

- [`math\transform\cwt`](../../docs/core_catalog/bindings/math.lm2#L41078)

  **Форма вызова [`cwt`](../../docs/core_catalog/bindings/math.lm2#L41078):**

  ```lm2
  math\transform\wavelib\cwt(input_wt input_inp)
  ```

  **Реализация C:** [wavelib.c:1569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1569)

  Источник: [wavelib.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-265) · [Адаптер LMX: math.lm2:41071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41071)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_d675fb6f8a0a8996).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:265 (wavelib: cwt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-265) · [Адаптер LMX: math.lm2:41071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41071)

- [`math\transform\cwt_free`](../../docs/core_catalog/bindings/math.lm2#L40963)

  **Форма вызова [`cwt_free`](../../docs/core_catalog/bindings/math.lm2#L40963):**

  ```lm2
  math\transform\wavelib\cwt_free(input_object)
  ```

  <a id="worked-capi_bc0457d07f3f13ac"></a>
  **Пример на LMX · `cwt_free`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      math\transform\wavelib\cwt_free(object)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `cwt_free`.

  **Реализация C:** [wavelib.c:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4280)

  Источник: [wavelib.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-307) · [Адаптер LMX: math.lm2:40958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40958)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_bc0457d07f3f13ac).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:307 (wavelib: cwt_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-307) · [Адаптер LMX: math.lm2:40958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40958)

- [`math\transform\cwt_init`](../../docs/core_catalog/bindings/math.lm2#L41066)

  **Форма вызова [`cwt_init`](../../docs/core_catalog/bindings/math.lm2#L41066):**

  ```lm2
  math\transform\wavelib\cwt_init(input_wave input_param input_siglength input_dt input_J)
  ```

  **Реализация C:** [wavelib.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-274)

  Источник: [wavelib.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-169) · [Адаптер LMX: math.lm2:41052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41052)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_de5b76bbc2a5a5df).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:169 (wavelib: cwt_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-169) · [Адаптер LMX: math.lm2:41052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41052)

- [`math\transform\cwt_summary`](../../docs/core_catalog/bindings/math.lm2#L40972)

  **Форма вызова [`cwt_summary`](../../docs/core_catalog/bindings/math.lm2#L40972):**

  ```lm2
  math\transform\wavelib\cwt_summary(input_wt)
  ```

  **Реализация C:** [wavelib.c:4199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4199)

  Источник: [wavelib.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-295) · [Адаптер LMX: math.lm2:40967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40967)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_a89e9ec527fed634).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:295 (wavelib: cwt_summary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-295) · [Адаптер LMX: math.lm2:40967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40967)

- [`math\transform\dwt`](../../docs/core_catalog/bindings/math.lm2#L41428)

  **Форма вызова [`dwt`](../../docs/core_catalog/bindings/math.lm2#L41428):**

  ```lm2
  math\transform\wavelib\dwt(input_wt input_inp)
  ```

  **Реализация C:** [wavelib.c:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-728)

  Источник: [wavelib.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-215) · [Адаптер LMX: math.lm2:41421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41421)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_895eada2929b4390).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:215 (wavelib: dwt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-215) · [Адаптер LMX: math.lm2:41421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41421)

  <a id="scenario-more_science_haar_reconstruction"></a>
  **Разложение Хаара и восстановление**

  Разложим восемь отсчётов [1,…,8] на один уровень вейвлетом Хаара. Коэффициенты разделяют локальные средние и изменения соседних отсчётов.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  HaarReconstruction:
      return: int
      run:
          [8]double: input := [1, 2, 3, 4, 5, 6, 7, 8]
          [8]double: output
          math\transform\wavelib\wave_object: wave := math\transform\wave_init("haar")
          Standard\assert(wave != 0)
          math\transform\wavelib\wt_object: transform := math\transform\wt_init(wave "dwt" 8 1)
          Standard\assert(transform != 0)
          math\transform\dwt(transform @input[0])
          math\transform\idwt(transform @output[0])
          int: i := 0
          while: i < 8
              Standard\assert(math\fabs(output[i] - input[i]) < 1e-12)
              i := i + 1
          math\transform\wt_free(transform)
          math\transform\wave_free(wave)
          Standard\puts("Haar reconstruction = [1, 2, 3, 4, 5, 6, 7, 8]")
          return: 0
  ```

  Обратное преобразование восстанавливает все восемь чисел с абсолютной ошибкой меньше 10⁻¹². После проверки освободим объект преобразования, затем вейвлет.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_haar_reconstruction.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_haar_reconstruction.lm3&lang=ru&ref=main#line-1)

- [`math\transform\dwt2`](../../docs/core_catalog/bindings/math.lm2#L41323)

  **Форма вызова [`dwt2`](../../docs/core_catalog/bindings/math.lm2#L41323):**

  ```lm2
  math\transform\wavelib\dwt2(input_wt input_inp)
  ```

  **Реализация C:** [wavelib.c:3362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3362)

  Источник: [wavelib.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-271) · [Адаптер LMX: math.lm2:41315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41315)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_91055192f2ec3460).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:271 (wavelib: dwt2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-271) · [Адаптер LMX: math.lm2:41315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41315)

- [`math\transform\getCWTScaleLength`](../../docs/core_catalog/bindings/math.lm2#L41012)

  **Пример LMX:**

  ```lm2
  math\transform\wavelib\getCWTScaleLength(8)
  ```

  Ожидаемый результат — `4`.

  **Форма вызова [`getCWTScaleLength`](../../docs/core_catalog/bindings/math.lm2#L41012):**

  ```lm2
  math\transform\wavelib\getCWTScaleLength(input_N)
  ```

  **Реализация C:** [wavelib.c:1506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1506)

  Источник: [wavelib.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-269) · [Адаптер LMX: math.lm2:41007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41007)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_083f8084ae837c48).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:269 (wavelib: getCWTScaleLength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-269) · [Адаптер LMX: math.lm2:41007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41007)

- [`math\transform\getDWTRecCoeff`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_0c1d0e18a62c03e8)

  **Форма вызова `getDWTRecCoeff`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [wauxlib.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=ru#line-49) · [Описание LMX: base_wavelib.lmx:63](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=ru#line-63)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_0c1d0e18a62c03e8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\icwt`](../../docs/core_catalog/bindings/math.lm2#L41138)

  **Форма вызова [`icwt`](../../docs/core_catalog/bindings/math.lm2#L41138):**

  ```lm2
  math\transform\wavelib\icwt(input_wt input_cwtop)
  ```

  **Реализация C:** [wavelib.c:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1601)

  Источник: [wavelib.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-267) · [Адаптер LMX: math.lm2:41131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41131)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_d6cd8b2ded2a6820).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:267 (wavelib: icwt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-267) · [Адаптер LMX: math.lm2:41131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41131)

- [`math\transform\idwt`](../../docs/core_catalog/bindings/math.lm2#L41454)

  **Форма вызова [`idwt`](../../docs/core_catalog/bindings/math.lm2#L41454):**

  ```lm2
  math\transform\wavelib\idwt(input_wt input_dwtop)
  ```

  **Реализация C:** [wavelib.c:1677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1677)

  Источник: [wavelib.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-217) · [Адаптер LMX: math.lm2:41447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41447)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_5279029d14eeb6b2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:217 (wavelib: idwt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-217) · [Адаптер LMX: math.lm2:41447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41447)

- [`math\transform\idwt2`](../../docs/core_catalog/bindings/math.lm2#L41372)

  **Форма вызова [`idwt2`](../../docs/core_catalog/bindings/math.lm2#L41372):**

  ```lm2
  math\transform\wavelib\idwt2(input_wt input_wavecoeff input_oup)
  ```

  **Реализация C:** [wavelib.c:3509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3509)

  Источник: [wavelib.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-273) · [Адаптер LMX: math.lm2:41363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41363)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_f4b9fc531a026ab8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:273 (wavelib: idwt2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-273) · [Адаптер LMX: math.lm2:41363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41363)

- [`math\transform\imodwt`](../../docs/core_catalog/bindings/math.lm2#L41461)

  **Форма вызова [`imodwt`](../../docs/core_catalog/bindings/math.lm2#L41461):**

  ```lm2
  math\transform\wavelib\imodwt(input_wt input_dwtop)
  ```

  **Реализация C:** [wavelib.c:3250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3250)

  Источник: [wavelib.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-235) · [Адаптер LMX: math.lm2:41447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41447)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_a8e56604ba74221f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:235 (wavelib: imodwt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-235) · [Адаптер LMX: math.lm2:41447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41447)

- [`math\transform\imodwt2`](../../docs/core_catalog/bindings/math.lm2#L41380)

  **Форма вызова [`imodwt2`](../../docs/core_catalog/bindings/math.lm2#L41380):**

  ```lm2
  math\transform\wavelib\imodwt2(input_wt input_wavecoeff input_oup)
  ```

  **Реализация C:** [wavelib.c:3940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3940)

  Источник: [wavelib.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-281) · [Адаптер LMX: math.lm2:41363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41363)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_eb8b5adcab67359f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:281 (wavelib: imodwt2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-281) · [Адаптер LMX: math.lm2:41363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41363)

- [`math\transform\modwt`](../../docs/core_catalog/bindings/math.lm2#L41435)

  **Форма вызова [`modwt`](../../docs/core_catalog/bindings/math.lm2#L41435):**

  ```lm2
  math\transform\wavelib\modwt(input_wt input_inp)
  ```

  **Реализация C:** [wavelib.c:2852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-2852)

  Источник: [wavelib.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-233) · [Адаптер LMX: math.lm2:41421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41421)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_4cbfdb077a9212a6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:233 (wavelib: modwt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-233) · [Адаптер LMX: math.lm2:41421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41421)

- [`math\transform\modwt2`](../../docs/core_catalog/bindings/math.lm2#L41330)

  **Форма вызова [`modwt2`](../../docs/core_catalog/bindings/math.lm2#L41330):**

  ```lm2
  math\transform\wavelib\modwt2(input_wt input_inp)
  ```

  **Реализация C:** [wavelib.c:3852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3852)

  Источник: [wavelib.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-279) · [Адаптер LMX: math.lm2:41315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41315)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_93500a763908665b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:279 (wavelib: modwt2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-279) · [Адаптер LMX: math.lm2:41315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41315)

- [`math\transform\modwtshrink`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_b0e045fa22c4dbad)

  **Форма вызова `modwtshrink`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [wauxlib.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=ru#line-35) · [Описание LMX: base_wavelib.lmx:81](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=ru#line-81)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_b0e045fa22c4dbad).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\setCWTPadding`](../../docs/core_catalog/bindings/math.lm2#L41126)

  **Форма вызова [`setCWTPadding`](../../docs/core_catalog/bindings/math.lm2#L41126):**

  ```lm2
  math\transform\wavelib\setCWTPadding(input_wt input_pad)
  ```

  **Реализация C:** [wavelib.c:1560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1560)

  Источник: [wavelib.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-263) · [Адаптер LMX: math.lm2:41119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41119)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_6480121d76a261bc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:263 (wavelib: setCWTPadding)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-263) · [Адаптер LMX: math.lm2:41119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41119)

- [`math\transform\setCWTScaleVector`](../../docs/core_catalog/bindings/math.lm2#L41096)

  **Форма вызова [`setCWTScaleVector`](../../docs/core_catalog/bindings/math.lm2#L41096):**

  ```lm2
  math\transform\wavelib\setCWTScaleVector(input_wt input_scale input_J input_s0 input_dj)
  ```

  **Реализация C:** [wavelib.c:1544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1544)

  Источник: [wavelib.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-261) · [Адаптер LMX: math.lm2:41083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41083)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_2b8053aa691877ca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:261 (wavelib: setCWTScaleVector)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-261) · [Адаптер LMX: math.lm2:41083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41083)

- [`math\transform\setCWTScales`](../../docs/core_catalog/bindings/math.lm2#L41114)

  **Форма вызова [`setCWTScales`](../../docs/core_catalog/bindings/math.lm2#L41114):**

  ```lm2
  math\transform\wavelib\setCWTScales(input_wt input_s0 input_dj input_type input_power)
  ```

  **Реализация C:** [wavelib.c:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1518)

  Источник: [wavelib.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-259) · [Адаптер LMX: math.lm2:41101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41101)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_4fc875d5f0ca72b6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:259 (wavelib: setCWTScales)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-259) · [Адаптер LMX: math.lm2:41101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41101)

- [`math\transform\setDWT2Extension`](../../docs/core_catalog/bindings/math.lm2#L41310)

  **Форма вызова [`setDWT2Extension`](../../docs/core_catalog/bindings/math.lm2#L41310):**

  ```lm2
  math\transform\wavelib\setDWT2Extension(input_wt input_extension)
  ```

  **Реализация C:** [wavelib.c:3303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3303)

  Источник: [wavelib.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-245) · [Адаптер LMX: math.lm2:41303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41303)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_a96fe56d3993c3d2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:245 (wavelib: setDWT2Extension)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-245) · [Адаптер LMX: math.lm2:41303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41303)

- [`math\transform\setDWTExtension`](../../docs/core_catalog/bindings/math.lm2#L41416)

  **Форма вызова [`setDWTExtension`](../../docs/core_catalog/bindings/math.lm2#L41416):**

  ```lm2
  math\transform\wavelib\setDWTExtension(input_wt input_extension)
  ```

  **Реализация C:** [wavelib.c:3264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3264)

  Источник: [wavelib.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-239) · [Адаптер LMX: math.lm2:41409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41409)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_b82e62778c552dbe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:239 (wavelib: setDWTExtension)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-239) · [Адаптер LMX: math.lm2:41409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41409)

<a id="example-capi_083f8084ae837c48"></a>
### Пример на LMX · `getCWTScaleLength`

Для восьми отсчётов сигнала оценим размер сетки непрерывного вейвлет-преобразования. Каждый масштаб описывает сигнал с одной степенью детализации.

```lm2
ScalePositions:
    return: int
    run:
        int: samples := 8
        int: scales := math\transform\wavelib\getCWTScaleLength(samples)
        return: scales * samples
```

Библиотека предлагает 4 масштаба. По 8 позиций на масштаб дают 32 позиции в сетке.

[`getCWTScaleLength`](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_083f8084ae837c48) · [Исходные данные](../../docs/core_catalog/bindings/base_wavelib.help.lm2#L42) · [Проверка вызова](../../docs/core_catalog/bindings/base_wavelib.help.lm2#L54)

**Практические примеры**

- [Разложение Хаара и восстановление](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#scenario-more_science_haar_reconstruction)

<a id="purpose-plans"></a>
## Планы, размеры и рабочая память

План и рабочие буферы создаются для выбранного размера и формата. Проверка допустимой длины и выбор следующего подходящего размера предшествуют выделению памяти.

| Аргументы | Назначение и использование |
| --- | --- |
| `wt`, `obj`, `object` | Объект плана, настройки которого читаются/меняются или память освобождается. |
| `wname`, `wave`, `method`, `extension`, `J`, `siglength`, `N` | Wavelet, метод, продолжение границ, уровни разложения и длина сигнала. |
| `inp`, `signal`, `X`, `Y`, `wavecoeffs`, `coeffs`, `rows` | Сигнал или матрица входных данных и коэффициенты; `rows` задаёт число строк двумерного случая. |
| `denoised`, `thresh`, `level` | Выходной сигнал после удаления шума, способ порога и выбранный уровень. |

- [`math\transform\conv_init`](../../docs/core_catalog/bindings/math.lm2#L41023)

  **Форма вызова [`conv_init`](../../docs/core_catalog/bindings/math.lm2#L41023):**

  ```lm2
  math\transform\wavelib\conv_init(input_N input_L)
  ```

  **Реализация C:** [conv.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fconv.c&lang=ru#line-55)

  Источник: [wavelib.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:41016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41016)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_211e472aa0d2e50a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:74 (wavelib: conv_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:41016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41016)

- [`math\transform\denoise`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_d610d69a996555e0)

  **Форма вызова `denoise`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [wauxlib.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=ru#line-37) · [Описание LMX: base_wavelib.lmx:51](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=ru#line-51)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_d610d69a996555e0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\denoise_free`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_9642732f986c3705)

  **Форма вызова `denoise_free`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [wauxlib.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=ru#line-47) · [Описание LMX: base_wavelib.lmx:52](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=ru#line-52)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_9642732f986c3705).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\denoise_init`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_db1209f59b05c66c)

  **Форма вызова `denoise_init`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [wauxlib.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=ru#line-15) · [Описание LMX: base_wavelib.lmx:53](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=ru#line-53)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_db1209f59b05c66c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\dispWT2Coeffs`](../../docs/core_catalog/bindings/math.lm2#L41151)

  **Форма вызова [`dispWT2Coeffs`](../../docs/core_catalog/bindings/math.lm2#L41151):**

  ```lm2
  math\transform\wavelib\dispWT2Coeffs(input_A input_row input_col)
  ```

  **Реализация C:** [wavelib.c:4047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4047)

  Источник: [wavelib.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-285) · [Адаптер LMX: math.lm2:41143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41143)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_f6555ebbfb3adab5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:285 (wavelib: dispWT2Coeffs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-285) · [Адаптер LMX: math.lm2:41143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41143)

- [`math\transform\dwpt`](../../docs/core_catalog/bindings/math.lm2#L41255)

  **Форма вызова [`dwpt`](../../docs/core_catalog/bindings/math.lm2#L41255):**

  ```lm2
  math\transform\wavelib\dwpt(input_wt input_inp)
  ```

  **Реализация C:** [wavelib.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1150)

  Источник: [wavelib.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-223) · [Адаптер LMX: math.lm2:41248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41248)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_43f032a6b968a7fa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:223 (wavelib: dwpt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-223) · [Адаптер LMX: math.lm2:41248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41248)

- [`math\transform\getDWPTCoeffs`](../../docs/core_catalog/bindings/math.lm2#L41286)

  **Форма вызова [`getDWPTCoeffs`](../../docs/core_catalog/bindings/math.lm2#L41286):**

  ```lm2
  math\transform\wavelib\getDWPTCoeffs(input_wt input_X input_Y input_coeffs input_N)
  ```

  **Реализация C:** [wavelib.c:1455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1455)

  Источник: [wavelib.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-257) · [Адаптер LMX: math.lm2:41273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41273)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_e570752fc1ab069e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:257 (wavelib: getDWPTCoeffs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-257) · [Адаптер LMX: math.lm2:41273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41273)

- [`math\transform\getDWPTNodelength`](../../docs/core_catalog/bindings/math.lm2#L41268)

  **Форма вызова [`getDWPTNodelength`](../../docs/core_catalog/bindings/math.lm2#L41268):**

  ```lm2
  math\transform\wavelib\getDWPTNodelength(input_wt input_X)
  ```

  <a id="worked-capi_4a1f3d25be4691a1"></a>
  **Пример на LMX · `getDWPTNodelength`**

  Сравним результат `getDWPTNodelength` с порогом 16, включая саму границу.

  ```lm2
  int: measured := math\transform\wavelib\getDWPTNodelength(wt X)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [wavelib.c:1400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1400)

  Источник: [wavelib.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-255) · [Адаптер LMX: math.lm2:41260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41260)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_4a1f3d25be4691a1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:255 (wavelib: getDWPTNodelength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-255) · [Адаптер LMX: math.lm2:41260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41260)

- [`math\transform\getDWTmra`](../../docs/core_catalog/bindings/math.lm2#L41485)

  **Форма вызова [`getDWTmra`](../../docs/core_catalog/bindings/math.lm2#L41485):**

  ```lm2
  math\transform\wavelib\getDWTmra(input_wt input_wavecoeffs)
  ```

  **Реализация C:** [wavelib.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-986)

  Источник: [wavelib.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-219) · [Адаптер LMX: math.lm2:41476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41476) · [wavelib.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-986)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_868cb5a788edd286).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:219 (wavelib: getDWTmra)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-219) · [Адаптер LMX: math.lm2:41476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41476)

- [`math\transform\getMODWTmra`](../../docs/core_catalog/bindings/math.lm2#L41493)

  **Форма вызова [`getMODWTmra`](../../docs/core_catalog/bindings/math.lm2#L41493):**

  ```lm2
  math\transform\wavelib\getMODWTmra(input_wt input_wavecoeffs)
  ```

  **Реализация C:** [wavelib.c:2943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-2943)

  Источник: [wavelib.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-237) · [Адаптер LMX: math.lm2:41476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41476) · [wavelib.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-986)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_4e368fa64c89e437).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:237 (wavelib: getMODWTmra)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-237) · [Адаптер LMX: math.lm2:41476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41476)

- [`math\transform\getSWTmra`](../../docs/core_catalog/bindings/math.lm2#L41501)

  **Форма вызова [`getSWTmra`](../../docs/core_catalog/bindings/math.lm2#L41501):**

  ```lm2
  math\transform\wavelib\getSWTmra(input_wt input_wavecoeffs)
  ```

  **Реализация C:** [wavelib.c:2468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-2468)

  Источник: [wavelib.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-231) · [Адаптер LMX: math.lm2:41476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41476) · [wavelib.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-986)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_b2f5e120252935c9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:231 (wavelib: getSWTmra)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-231) · [Адаптер LMX: math.lm2:41476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41476)

- [`math\transform\getWT2Coeffs`](../../docs/core_catalog/bindings/math.lm2#L41358)

  **Форма вызова [`getWT2Coeffs`](../../docs/core_catalog/bindings/math.lm2#L41358):**

  ```lm2
  math\transform\wavelib\getWT2Coeffs(input_wt input_wcoeffs input_level input_type input_rows input_cols)
  ```

  **Реализация C:** [wavelib.c:4001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4001)

  Источник: [wavelib.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-283) · [Адаптер LMX: math.lm2:41342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41342)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_7decb97f79f1ddb0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:283 (wavelib: getWT2Coeffs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-283) · [Адаптер LMX: math.lm2:41342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41342)

- [`math\transform\getWTREECoeffs`](../../docs/core_catalog/bindings/math.lm2#L41556)

  **Форма вызова [`getWTREECoeffs`](../../docs/core_catalog/bindings/math.lm2#L41556):**

  ```lm2
  math\transform\wavelib\getWTREECoeffs(input_wt input_X input_Y input_coeffs input_N)
  ```

  **Реализация C:** [wavelib.c:1416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1416)

  Источник: [wavelib.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-253) · [Адаптер LMX: math.lm2:41543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41543)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_60ebd134b37cc450).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:253 (wavelib: getWTREECoeffs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-253) · [Адаптер LMX: math.lm2:41543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41543)

- [`math\transform\getWTREENodelength`](../../docs/core_catalog/bindings/math.lm2#L41538)

  **Форма вызова [`getWTREENodelength`](../../docs/core_catalog/bindings/math.lm2#L41538):**

  ```lm2
  math\transform\wavelib\getWTREENodelength(input_wt input_X)
  ```

  **Реализация C:** [wavelib.c:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1384)

  Источник: [wavelib.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-251) · [Адаптер LMX: math.lm2:41530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41530)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_beeaeb65e382cfa3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:251 (wavelib: getWTREENodelength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-251) · [Адаптер LMX: math.lm2:41530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41530)

- [`math\transform\idwpt`](../../docs/core_catalog/bindings/math.lm2#L41298)

  **Форма вызова [`idwpt`](../../docs/core_catalog/bindings/math.lm2#L41298):**

  ```lm2
  math\transform\wavelib\idwpt(input_wt input_dwtop)
  ```

  **Реализация C:** [wavelib.c:1894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1894)

  Источник: [wavelib.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-225) · [Адаптер LMX: math.lm2:41291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41291)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_9db07e5a0b125fec).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:225 (wavelib: idwpt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-225) · [Адаптер LMX: math.lm2:41291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41291)

- [`math\transform\iswt`](../../docs/core_catalog/bindings/math.lm2#L41472)

  **Форма вызова [`iswt`](../../docs/core_catalog/bindings/math.lm2#L41472):**

  ```lm2
  math\transform\wavelib\iswt(input_wt input_swtop)
  ```

  **Реализация C:** [wavelib.c:2490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-2490)

  Источник: [wavelib.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-229) · [Адаптер LMX: math.lm2:41465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41465)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_d5e7efd9b40849da).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:229 (wavelib: iswt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-229) · [Адаптер LMX: math.lm2:41465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41465)

- [`math\transform\iswt2`](../../docs/core_catalog/bindings/math.lm2#L41393)

  **Форма вызова [`iswt2`](../../docs/core_catalog/bindings/math.lm2#L41393):**

  ```lm2
  math\transform\wavelib\iswt2(input_wt input_wavecoeffs input_oup)
  ```

  **Реализация C:** [wavelib.c:3764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3764)

  Источник: [wavelib.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-277) · [Адаптер LMX: math.lm2:41384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41384)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_5f9fa70e79c28176).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:277 (wavelib: iswt2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-277) · [Адаптер LMX: math.lm2:41384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41384)

- [`math\transform\kfc_cleanup`](../../docs/core_catalog/bindings/math.lm2#L40156)

  освободить все кэшированные object

  **Форма вызова [`kfc_cleanup`](../../docs/core_catalog/bindings/math.lm2#L40156):**

  ```lm2
  math\transform\kissfft\kfc_cleanup()
  ```

  **Реализация C:** [kfc.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.c&lang=ru#line-63)

  Источник: [kfc.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.h&lang=ru#line-47) · [Адаптер LMX: math.lm2:40151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40151) · [kfc.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.h&lang=ru#line-48) · [Адаптер LMX: math.lm2:40151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40151)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_99508543c44899a0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\mad`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_953e0b2b1aed8f89)

  **Форма вызова `mad`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [wauxlib.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=ru#line-52) · [Описание LMX: base_wavelib.lmx:78](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=ru#line-78)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_953e0b2b1aed8f89).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\setDWPTEntropy`](../../docs/core_catalog/bindings/math.lm2#L41243)

  **Форма вызова [`setDWPTEntropy`](../../docs/core_catalog/bindings/math.lm2#L41243):**

  ```lm2
  math\transform\wavelib\setDWPTEntropy(input_wt input_entropy input_eparam)
  ```

  **Реализация C:** [wavelib.c:3328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3328)

  Источник: [wavelib.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-247) · [Адаптер LMX: math.lm2:41233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41233)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_a065b04b72bbe16a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:247 (wavelib: setDWPTEntropy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-247) · [Адаптер LMX: math.lm2:41233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41233)

- [`math\transform\setDWPTExtension`](../../docs/core_catalog/bindings/math.lm2#L41228)

  **Форма вызова [`setDWPTExtension`](../../docs/core_catalog/bindings/math.lm2#L41228):**

  ```lm2
  math\transform\wavelib\setDWPTExtension(input_wt input_extension)
  ```

  **Реализация C:** [wavelib.c:3290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3290)

  Источник: [wavelib.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-243) · [Адаптер LMX: math.lm2:41221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41221)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_4c62ac78d2aa3162).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:243 (wavelib: setDWPTExtension)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-243) · [Адаптер LMX: math.lm2:41221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41221)

- [`math\transform\setDenoiseMethod`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_48c76368f5cc260a)

  **Форма вызова `setDenoiseMethod`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [wauxlib.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=ru#line-39) · [Описание LMX: base_wavelib.lmx:89](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=ru#line-89)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_48c76368f5cc260a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\setDenoiseParameters`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_91b5dfa30ee38f07)

  **Форма вызова `setDenoiseParameters`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [wauxlib.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=ru#line-45) · [Описание LMX: base_wavelib.lmx:90](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=ru#line-90)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_91b5dfa30ee38f07).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\setDenoiseWTExtension`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4c3dca67b4a11b16)

  **Форма вызова `setDenoiseWTExtension`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [wauxlib.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=ru#line-43) · [Описание LMX: base_wavelib.lmx:91](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_4c3dca67b4a11b16).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\setDenoiseWTMethod`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4590f3bda001078f)

  **Форма вызова `setDenoiseWTMethod`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [wauxlib.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=ru#line-41) · [Описание LMX: base_wavelib.lmx:92](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=ru#line-92)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_4590f3bda001078f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\setWTConv`](../../docs/core_catalog/bindings/math.lm2#L41405)

  **Форма вызова [`setWTConv`](../../docs/core_catalog/bindings/math.lm2#L41405):**

  ```lm2
  math\transform\wavelib\setWTConv(input_wt input_cmethod)
  ```

  **Реализация C:** [wavelib.c:3349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3349)

  Источник: [wavelib.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-249) · [Адаптер LMX: math.lm2:41398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41398)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_e417438a54aed4ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:249 (wavelib: setWTConv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-249) · [Адаптер LMX: math.lm2:41398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41398)

- [`math\transform\setWTREEExtension`](../../docs/core_catalog/bindings/math.lm2#L41513)

  **Форма вызова [`setWTREEExtension`](../../docs/core_catalog/bindings/math.lm2#L41513):**

  ```lm2
  math\transform\wavelib\setWTREEExtension(input_wt input_extension)
  ```

  **Реализация C:** [wavelib.c:3277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3277)

  Источник: [wavelib.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-241) · [Адаптер LMX: math.lm2:41506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41506)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_d7beeea8e21e2cf4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:241 (wavelib: setWTREEExtension)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-241) · [Адаптер LMX: math.lm2:41506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41506)

- [`math\transform\sureshrink`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_b628ba5f93808aad)

  **Форма вызова `sureshrink`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [wauxlib.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=ru#line-33) · [Описание LMX: base_wavelib.lmx:95](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=ru#line-95)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_b628ba5f93808aad).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\swt`](../../docs/core_catalog/bindings/math.lm2#L41442)

  **Форма вызова [`swt`](../../docs/core_catalog/bindings/math.lm2#L41442):**

  ```lm2
  math\transform\wavelib\swt(input_wt input_inp)
  ```

  **Реализация C:** [wavelib.c:2311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-2311)

  Источник: [wavelib.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-227) · [Адаптер LMX: math.lm2:41421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41421)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_b772e5a05fcfeb27).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:227 (wavelib: swt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-227) · [Адаптер LMX: math.lm2:41421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41421)

- [`math\transform\swt2`](../../docs/core_catalog/bindings/math.lm2#L41337)

  **Форма вызова [`swt2`](../../docs/core_catalog/bindings/math.lm2#L41337):**

  ```lm2
  math\transform\wavelib\swt2(input_wt input_inp)
  ```

  **Реализация C:** [wavelib.c:3684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3684)

  Источник: [wavelib.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-275) · [Адаптер LMX: math.lm2:41315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41315)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_9c91e9acabef4a4c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:275 (wavelib: swt2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-275) · [Адаптер LMX: math.lm2:41315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41315)

- [`math\transform\visushrink`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_70adcb569b4fe9bf)

  **Форма вызова `visushrink`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [wauxlib.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=ru#line-31) · [Описание LMX: base_wavelib.lmx:98](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=ru#line-98)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_70adcb569b4fe9bf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\wave_free`](../../docs/core_catalog/bindings/math.lm2#L41585)

  **Форма вызова [`wave_free`](../../docs/core_catalog/bindings/math.lm2#L41585):**

  ```lm2
  math\transform\wavelib\wave_free(input_object)
  ```

  **Реализация C:** [wavelib.c:4264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4264)

  Источник: [wavelib.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-299) · [Адаптер LMX: math.lm2:41580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41580)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_a03d2a1a7379fb65).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:299 (wavelib: wave_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-299) · [Адаптер LMX: math.lm2:41580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41580)

- [`math\transform\wave_init`](../../docs/core_catalog/bindings/math.lm2#L40933)

  **Форма вызова [`wave_init`](../../docs/core_catalog/bindings/math.lm2#L40933):**

  ```lm2
  math\transform\wavelib\wave_init(input_wname)
  ```

  **Реализация C:** [wavelib.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-14)

  Источник: [wavelib.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-29) · [Адаптер LMX: math.lm2:40928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40928)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_32b928228bb44578).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:29 (wavelib: wave_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-29) · [Адаптер LMX: math.lm2:40928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40928)

- [`math\transform\wave_summary`](../../docs/core_catalog/bindings/math.lm2#L41576)

  **Форма вызова [`wave_summary`](../../docs/core_catalog/bindings/math.lm2#L41576):**

  ```lm2
  math\transform\wavelib\wave_summary(input_obj)
  ```

  **Реализация C:** [wavelib.c:4060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4060)

  Источник: [wavelib.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-287) · [Адаптер LMX: math.lm2:41571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41571)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_8769c93ac9a85ba3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:287 (wavelib: wave_summary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-287) · [Адаптер LMX: math.lm2:41571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41571)

- [`math\transform\wpt_free`](../../docs/core_catalog/bindings/math.lm2#L41605)

  **Форма вызова [`wpt_free`](../../docs/core_catalog/bindings/math.lm2#L41605):**

  ```lm2
  math\transform\wavelib\wpt_free(input_object)
  ```

  **Реализация C:** [wavelib.c:4276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4276)

  Источник: [wavelib.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-305) · [Адаптер LMX: math.lm2:41600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41600)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_163639cb77e47a2a).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:305 (wavelib: wpt_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-305) · [Адаптер LMX: math.lm2:41600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41600)

- [`math\transform\wpt_init`](../../docs/core_catalog/bindings/math.lm2#L41202)

  **Форма вызова [`wpt_init`](../../docs/core_catalog/bindings/math.lm2#L41202):**

  ```lm2
  math\transform\wavelib\wpt_init(input_wave input_siglength input_J)
  ```

  **Реализация C:** [wavelib.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-198)

  Источник: [wavelib.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-139) · [Адаптер LMX: math.lm2:41192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41192)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_6b5751ec676b5fc7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:139 (wavelib: wpt_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-139) · [Адаптер LMX: math.lm2:41192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41192)

- [`math\transform\wpt_summary`](../../docs/core_catalog/bindings/math.lm2#L41614)

  **Форма вызова [`wpt_summary`](../../docs/core_catalog/bindings/math.lm2#L41614):**

  ```lm2
  math\transform\wavelib\wpt_summary(input_wt)
  ```

  **Реализация C:** [wavelib.c:4158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4158)

  Источник: [wavelib.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-293) · [Адаптер LMX: math.lm2:41609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41609)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_acd1d5ad4a3e735e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:293 (wavelib: wpt_summary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-293) · [Адаптер LMX: math.lm2:41609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41609)

- [`math\transform\wt2_free`](../../docs/core_catalog/bindings/math.lm2#L41634)

  **Форма вызова [`wt2_free`](../../docs/core_catalog/bindings/math.lm2#L41634):**

  ```lm2
  math\transform\wavelib\wt2_free(input_wt)
  ```

  **Реализация C:** [wavelib.c:4284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4284)

  Источник: [wavelib.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-309) · [Адаптер LMX: math.lm2:41629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41629)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_496716d982e9e6dc).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:309 (wavelib: wt2_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-309) · [Адаптер LMX: math.lm2:41629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41629)

- [`math\transform\wt2_init`](../../docs/core_catalog/bindings/math.lm2#L41187)

  **Форма вызова [`wt2_init`](../../docs/core_catalog/bindings/math.lm2#L41187):**

  ```lm2
  math\transform\wavelib\wt2_init(input_wave input_method input_rows input_cols input_J)
  ```

  **Реализация C:** [wavelib.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-369)

  Источник: [wavelib.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-196) · [Адаптер LMX: math.lm2:41173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41173)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_e417b9633363c89d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:196 (wavelib: wt2_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-196) · [Адаптер LMX: math.lm2:41173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41173)

- [`math\transform\wt2_summary`](../../docs/core_catalog/bindings/math.lm2#L41640)

  **Форма вызова [`wt2_summary`](../../docs/core_catalog/bindings/math.lm2#L41640):**

  ```lm2
  math\transform\wavelib\wt2_summary(input_wt)
  ```

  **Реализация C:** [wavelib.c:4223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4223)

  Источник: [wavelib.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-297) · [Адаптер LMX: math.lm2:41629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41629)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_21eee4040705c64e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:297 (wavelib: wt2_summary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-297) · [Адаптер LMX: math.lm2:41629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41629)

- [`math\transform\wt_free`](../../docs/core_catalog/bindings/math.lm2#L41660)

  **Форма вызова [`wt_free`](../../docs/core_catalog/bindings/math.lm2#L41660):**

  ```lm2
  math\transform\wavelib\wt_free(input_object)
  ```

  **Реализация C:** [wavelib.c:4268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4268)

  Источник: [wavelib.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-301) · [Адаптер LMX: math.lm2:41655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41655)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_b2b384b494bafc16).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:301 (wavelib: wt_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-301) · [Адаптер LMX: math.lm2:41655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41655)

- [`math\transform\wt_init`](../../docs/core_catalog/bindings/math.lm2#L41168)

  **Форма вызова [`wt_init`](../../docs/core_catalog/bindings/math.lm2#L41168):**

  ```lm2
  math\transform\wavelib\wt_init(input_wave input_method input_siglength input_J)
  ```

  **Реализация C:** [wavelib.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-40)

  Источник: [wavelib.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:41156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41156)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_5376050f6d67c1a1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:86 (wavelib: wt_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:41156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41156)

- [`math\transform\wt_summary`](../../docs/core_catalog/bindings/math.lm2#L41669)

  **Форма вызова [`wt_summary`](../../docs/core_catalog/bindings/math.lm2#L41669):**

  ```lm2
  math\transform\wavelib\wt_summary(input_wt)
  ```

  **Реализация C:** [wavelib.c:4093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4093)

  Источник: [wavelib.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-289) · [Адаптер LMX: math.lm2:41664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41664)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_32fcd698d8ec8ca5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:289 (wavelib: wt_summary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-289) · [Адаптер LMX: math.lm2:41664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41664)

- [`math\transform\wtree`](../../docs/core_catalog/bindings/math.lm2#L41525)

  **Форма вызова [`wtree`](../../docs/core_catalog/bindings/math.lm2#L41525):**

  ```lm2
  math\transform\wavelib\wtree(input_wt input_inp)
  ```

  **Реализация C:** [wavelib.c:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1008)

  Источник: [wavelib.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-221) · [Адаптер LMX: math.lm2:41518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41518)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_1728cff4783058d9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:221 (wavelib: wtree)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-221) · [Адаптер LMX: math.lm2:41518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41518)

- [`math\transform\wtree_free`](../../docs/core_catalog/bindings/math.lm2#L41689)

  **Форма вызова [`wtree_free`](../../docs/core_catalog/bindings/math.lm2#L41689):**

  ```lm2
  math\transform\wavelib\wtree_free(input_object)
  ```

  **Реализация C:** [wavelib.c:4272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4272)

  Источник: [wavelib.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-303) · [Адаптер LMX: math.lm2:41684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41684)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_4c69c8588e95ea15).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:303 (wavelib: wtree_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-303) · [Адаптер LMX: math.lm2:41684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41684)

- [`math\transform\wtree_init`](../../docs/core_catalog/bindings/math.lm2#L41216)

  **Форма вызова [`wtree_init`](../../docs/core_catalog/bindings/math.lm2#L41216):**

  ```lm2
  math\transform\wavelib\wtree_init(input_wave input_siglength input_J)
  ```

  **Реализация C:** [wavelib.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-136)

  Источник: [wavelib.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-112) · [Адаптер LMX: math.lm2:41206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41206)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_3cdd0875904a0ed8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:112 (wavelib: wtree_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-112) · [Адаптер LMX: math.lm2:41206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41206)

- [`math\transform\wtree_summary`](../../docs/core_catalog/bindings/math.lm2#L41698)

  **Форма вызова [`wtree_summary`](../../docs/core_catalog/bindings/math.lm2#L41698):**

  ```lm2
  math\transform\wavelib\wtree_summary(input_wt)
  ```

  **Реализация C:** [wavelib.c:4126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4126)

  Источник: [wavelib.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-291) · [Адаптер LMX: math.lm2:41693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41693)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_d1a6083cb1671f35).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:291 (wavelib: wtree_summary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-291) · [Адаптер LMX: math.lm2:41693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41693)

[Все группы операторов](../operators.ru.md)
