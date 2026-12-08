# Преобразования сигналов

Преобразования сигналов — библиотеки KISS FFT, PFFFT и wavelib.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\transform`.

Перед преобразованием задайте длину, направление и вещественный или комплексный формат. Повторные преобразования одного размера используют подготовленный план. Wavelet-преобразования дополнительно выбирают wavelet и уровни разложения.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| KISS FFT | [Справка](../../docs/core_catalog/bindings/base_kissfft.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L40251) | Компактное FFT со смешанными основаниями. |
| wavelib | [Справка](../../docs/core_catalog/bindings/base_wavelib.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L41295) | Дискретные, пакетные и непрерывные вейвлет-преобразования. |
| PFFFT | [Справка](../../docs/core_catalog/bindings/numeric_extra_pffft.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L40579) | FFT одинарной и двойной точности с выровненными буферами и ограничениями размера для конкретного преобразования. |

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

- [`math\transform\fft_init`](../../docs/core_catalog/bindings/math.lm2#L41403)

  hsfft.c

  **Форма вызова [`fft_init`](../../docs/core_catalog/bindings/math.lm2#L41403):**

  ```lm2
  math\transform\wavelib\fft_init(input_N input_sgn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hsfft.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fhsfft.c&lang=ru#line-11)

  Источник: [hsfft.c:1](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/src/hsfft.c#L1) · [wavelib.h:52](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_f17cead4809255ae).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: fft_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L52)

- [`math\transform\fft_real_init`](../../docs/core_catalog/bindings/math.lm2#L41415)

  реальный.с

  **Форма вызова [`fft_real_init`](../../docs/core_catalog/bindings/math.lm2#L41415):**

  ```lm2
  math\transform\wavelib\fft_real_init(input_N input_sgn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [real.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Freal.c&lang=ru#line-10)

  Источник: [real.c:1](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/src/real.c#L1) · [wavelib.h:65](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_f9816f5992956126).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: fft_real_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L65)

- [`math\transform\kfc_fft`](../../docs/core_catalog/bindings/math.lm2#L40421)

  передовой комплекс FFT

  **Форма вызова [`kfc_fft`](../../docs/core_catalog/bindings/math.lm2#L40421):**

  ```lm2
  math\transform\kissfft\kfc_fft(input_nfft input_fin input_fout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kfc.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.c&lang=ru#line-75)

  Источник: [kfc.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L42) · [kfc.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_efbe456a765fdfa1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kfc_ifft`](../../docs/core_catalog/bindings/math.lm2#L40429)

  обратный комплекс FFT

  **Форма вызова [`kfc_ifft`](../../docs/core_catalog/bindings/math.lm2#L40429):**

  ```lm2
  math\transform\kissfft\kfc_ifft(input_nfft input_fin input_fout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kfc.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.c&lang=ru#line-80)

  Источник: [kfc.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L44) · [kfc.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_4d486dcd91cde067).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fft`](../../docs/core_catalog/bindings/math.lm2#L40443)

  kiss_fft(cfg,in_out_buf)

  **Форма вызова [`kiss_fft`](../../docs/core_catalog/bindings/math.lm2#L40443):**

  ```lm2
  math\transform\kissfft\kiss_fft(input_cfg input_fin input_fout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kiss_fft.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=ru#line-397)

  Источник: [kiss_fft.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L119) · [kiss_fft.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_fe71bec71a4ba0fb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fft_alloc`](../../docs/core_catalog/bindings/math.lm2#L40392)

  kiss_fft_alloc

  **Форма вызова [`kiss_fft_alloc`](../../docs/core_catalog/bindings/math.lm2#L40392):**

  ```lm2
  math\transform\kissfft\kiss_fft_alloc(input_nfft input_inverse_fft input_mem input_lenmem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kiss_fft.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=ru#line-337)

  Источник: [kiss_fft.c:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.c#L330) · [kiss_fft.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_8318dc5908d4364d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fft_cleanup`](../../docs/core_catalog/bindings/math.lm2#L40546)

  Очищает часть memory, которая управляется внутри. Вызывать не обязательно, но перед выходом вы можете очистить выходные данные compiler.

  **Форма вызова [`kiss_fft_cleanup`](../../docs/core_catalog/bindings/math.lm2#L40546):**

  ```lm2
  math\transform\kissfft\kiss_fft_cleanup()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [kiss_fft.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=ru#line-403)

  Источник: [kiss_fft.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L140) · [kiss_fft.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_6b5e51bf4cb6ae9f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fft_next_fast_size`](../../docs/core_catalog/bindings/math.lm2#L40280)

  Возвращает наименьшее integer k, такое, что k>=n и k имеет только множители "fast" (2,3,5)

  **Пример LMX:**

  ```lm2
  math\transform\kissfft\kiss_fft_next_fast_size(17)
  ```

  Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 18. Пример не запускался (NOT_RUN).

  **Форма вызова [`kiss_fft_next_fast_size`](../../docs/core_catalog/bindings/math.lm2#L40280):**

  ```lm2
  math\transform\kissfft\kiss_fft_next_fast_size(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kiss_fft.c:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=ru#line-408)

  Источник: [kiss_fft.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L147) · [kiss_fft.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_4488a19c73e22051).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fft_stride`](../../docs/core_catalog/bindings/math.lm2#L40459)

  Более общая версия вышеуказанной function. Он считывает входные данные из каждой N-й выборки.

  **Форма вызова [`kiss_fft_stride`](../../docs/core_catalog/bindings/math.lm2#L40459):**

  ```lm2
  math\transform\kissfft\kiss_fft_stride(input_cfg input_fin input_fout input_fin_stride)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kiss_fft.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=ru#line-371)

  Источник: [kiss_fft.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L131) · [kiss_fft.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_55a4d7c587d73fca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fftnd`](../../docs/core_catalog/bindings/math.lm2#L40473)

  Это работает, рассматривая одно измерение за раз.

  **Форма вызова [`kiss_fftnd`](../../docs/core_catalog/bindings/math.lm2#L40473):**

  ```lm2
  math\transform\kissfft\kiss_fftnd(input_cfg input_fin input_fout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kiss_fftnd.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftnd.c&lang=ru#line-156)

  Источник: [kiss_fftnd.c:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftnd.c#L94) · [kiss_fftnd.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftnd.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_c4861bb39d1b570d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fftnd_alloc`](../../docs/core_catalog/bindings/math.lm2#L40358)

  **Форма вызова [`kiss_fftnd_alloc`](../../docs/core_catalog/bindings/math.lm2#L40358):**

  ```lm2
  math\transform\kissfft\kiss_fftnd_alloc(input_dims input_ndims input_inverse_fft input_mem input_lenmem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kiss_fftnd.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftnd.c&lang=ru#line-20)

  Источник: [kiss_fftnd.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftnd.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_e00b29335be3d451).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fftndr`](../../docs/core_catalog/bindings/math.lm2#L40502)

  dims[0] должны быть четными

  **Форма вызова [`kiss_fftndr`](../../docs/core_catalog/bindings/math.lm2#L40502):**

  ```lm2
  math\transform\kissfft\kiss_fftndr(input_cfg input_timedata input_freqdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kiss_fftndr.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.c&lang=ru#line-74)

  Источник: [kiss_fftndr.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftndr.h#L24) · [kiss_fftndr.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftndr.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_4ca8e1bfccf3006f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fftndr_alloc`](../../docs/core_catalog/bindings/math.lm2#L40375)

  **Форма вызова [`kiss_fftndr_alloc`](../../docs/core_catalog/bindings/math.lm2#L40375):**

  ```lm2
  math\transform\kissfft\kiss_fftndr_alloc(input_dims input_ndims input_inverse_fft input_mem input_lenmem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kiss_fftndr.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.c&lang=ru#line-30)

  Источник: [kiss_fftndr.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftndr.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_853c2de1df470a8e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fftndri`](../../docs/core_catalog/bindings/math.lm2#L40488)

  входные временные данные имеют dims[0] X dims[1] X ... X dims[ndims-1] скалярные точки выходные данные частоты имеют dims[0] X dims[1] X ... X dims[ndims-1]/2+1 комплексные точки

  **Форма вызова [`kiss_fftndri`](../../docs/core_catalog/bindings/math.lm2#L40488):**

  ```lm2
  math\transform\kissfft\kiss_fftndri(input_cfg input_freqdata input_timedata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kiss_fftndr.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.c&lang=ru#line-100)

  Источник: [kiss_fftndr.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftndr.h#L35) · [kiss_fftndr.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftndr.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_4214401cc8fa50ce).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fftr`](../../docs/core_catalog/bindings/math.lm2#L40530)

  нффт должно быть четным

  **Форма вызова [`kiss_fftr`](../../docs/core_catalog/bindings/math.lm2#L40530):**

  ```lm2
  math\transform\kissfft\kiss_fftr(input_cfg input_timedata input_freqdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kiss_fftr.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.c&lang=ru#line-63)

  Источник: [kiss_fftr.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftr.h#L30) · [kiss_fftr.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftr.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_a3e765d3dfc10e81).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fftr_alloc`](../../docs/core_catalog/bindings/math.lm2#L40407)

  **Форма вызова [`kiss_fftr_alloc`](../../docs/core_catalog/bindings/math.lm2#L40407):**

  ```lm2
  math\transform\kissfft\kiss_fftr_alloc(input_nfft input_inverse_fft input_mem input_lenmem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kiss_fftr.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.c&lang=ru#line-21)

  Источник: [kiss_fftr.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftr.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_1bd7eeaf6e1b9b01).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fftri`](../../docs/core_catalog/bindings/math.lm2#L40516)

  Входные данные времени имеют скалярные точки nfft. Выходные данные частоты имеют комплексные точки nfft/2+1 .

  **Форма вызова [`kiss_fftri`](../../docs/core_catalog/bindings/math.lm2#L40516):**

  ```lm2
  math\transform\kissfft\kiss_fftri(input_cfg input_freqdata input_timedata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kiss_fftr.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.c&lang=ru#line-119)

  Источник: [kiss_fftr.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftr.h#L38) · [kiss_fftr.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftr.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_f184bbf783bbdf1e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\pffastconv_apply`](../../docs/core_catalog/bindings/math.lm2#L40765)

  Выполните быструю свертку.

  **Форма вызова [`pffastconv_apply`](../../docs/core_catalog/bindings/math.lm2#L40765):**

  ```lm2
  math\transform\pffft\pffastconv_apply(input_s input_input input_inputLen input_output input_applyFlush)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pffastconv.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-142)

  Источник: [pffastconv.h:149](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L149) · [pffastconv.h:174](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_8e7e537cd920f1cf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffastconv_apply](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L174)

- [`math\transform\pffastconv_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L41167)

  **Форма вызова [`pffastconv_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L41167):**

  ```lm2
  math\transform\pffft\pffastconv_destroy_setup(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pffastconv.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-128)

  Источник: [pffastconv.h:147](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L147) · [pffastconv.c:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pffft/src/pffastconv.c#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_afff1c9f7173eae8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffastconv_destroy_setup](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L147)

- [`math\transform\pffastconv_free`](../../docs/core_catalog/bindings/math.lm2#L41148)

  **Форма вызова [`pffastconv_free`](../../docs/core_catalog/bindings/math.lm2#L41148):**

  ```lm2
  math\transform\pffft\pffastconv_free(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pffastconv.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-32)

  Источник: [pffastconv.h:177](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L177) · [pffastconv.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pffft/src/pffastconv.c#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_23848ec2258efce2).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffastconv_free](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L177)

- [`math\transform\pffastconv_malloc`](../../docs/core_catalog/bindings/math.lm2#L41196)

  обнаружить вкус compiler

  **Форма вызова [`pffastconv_malloc`](../../docs/core_catalog/bindings/math.lm2#L41196):**

  ```lm2
  math\transform\pffft\pffastconv_malloc(input_nb_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pffastconv.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-27)

  Источник: [pffastconv.c:18](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/src/pffastconv.c#L18) · [pffastconv.h:176](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_096bbfdadcade5ba).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffastconv_malloc](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L176)

- [`math\transform\pffastconv_new_setup`](../../docs/core_catalog/bindings/math.lm2#L40674)

  подготовьтесь к выполнению быстрой свертки 'filterLen' с входными данными 'blockLen'. Выходные данные 'blockLen' могут быть больше, чтобы обеспечить быструю свертку.

  **Форма вызова [`pffastconv_new_setup`](../../docs/core_catalog/bindings/math.lm2#L40674):**

  ```lm2
  math\transform\pffft\pffastconv_new_setup(input_filterCoeffs input_filterLen input_blockLen input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pffastconv.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-57)

  Источник: [pffastconv.h:136](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L136) · [pffastconv.h:145](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_0a335932014b1ae5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffastconv_new_setup](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L145)

- [`math\transform\pffastconv_simd_size`](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_9c5dbab43042a659)

  верните 4 или 1, была ли включена поддержка инструкций SSE/Altivec при сборке pffft.c

  **Форма вызова `pffastconv_simd_size`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [pffastconv.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-37)

  Источник: [pffastconv.h:179](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L179) · [pffastconv.h:180](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_9c5dbab43042a659).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffastconv_simd_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L180)

- [`math\transform\pffft_aligned_free`](../../docs/core_catalog/bindings/math.lm2#L41153)

  **Форма вызова [`pffft_aligned_free`](../../docs/core_catalog/bindings/math.lm2#L41153):**

  ```lm2
  math\transform\pffft\pffft_aligned_free(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pffft_common.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-48)

  Источник: [pffft.h:320](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L320) · [pffft_common.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pffft/src/pffft_common.c#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_625135b660c577ff).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_aligned_free](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L320)

- [`math\transform\pffft_aligned_malloc`](../../docs/core_catalog/bindings/math.lm2#L41203)

  buffer float должны иметь правильное alignment (граница byte 16 на Intel и PowerPC). Эту function можно использовать для получения таких правильно выровненных buffer.

  **Форма вызова [`pffft_aligned_malloc`](../../docs/core_catalog/bindings/math.lm2#L41203):**

  ```lm2
  math\transform\pffft\pffft_aligned_malloc(input_nb_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pffft_common.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-47)

  Источник: [pffft.h:314](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L314) · [pffft.h:319](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_3c43fd9c8cec40c2).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_aligned_malloc](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L319)

- [`math\transform\pffft_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L41185)

  **Форма вызова [`pffft_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L41185):**

  ```lm2
  math\transform\pffft\pffft_destroy_setup(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pffft_priv_impl.h:2200 (FUNC_DESTROY)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2200)

  Источник: [pffft.h:135](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_bb07286e208ce8a1).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_destroy_setup](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L135)

- [`math\transform\pffft_is_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40638)

  простой помощник для определения степени 2 - возвращает bool

  **Форма вызова [`pffft_is_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40638):**

  ```lm2
  math\transform\pffft\pffft_is_power_of_two(input_N)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pffft_common.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-50)

  Источник: [pffft.h:299](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L299) · [pffft.h:300](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L300)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_188a6ab40bb54de2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_is_power_of_two](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L300)

- [`math\transform\pffft_is_valid_size`](../../docs/core_catalog/bindings/math.lm2#L40688)

  простой помощник для определения допустимого размера N - факторизуется в pffft_min_fft_size() с коэффициентами 2, 3, 5 , возвращает bool

  **Форма вызова [`pffft_is_valid_size`](../../docs/core_catalog/bindings/math.lm2#L40688):**

  ```lm2
  math\transform\pffft\pffft_is_valid_size(input_N input_cplx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pffft_priv_impl.h:91 (FUNC_IS_VALID_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-91)

  Источник: [pffft.h:302](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L302) · [pffft.h:306](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L306)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_a3e174b4f11c18dc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_is_valid_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L306)

- [`math\transform\pffft_min_fft_size`](../../docs/core_catalog/bindings/math.lm2#L41133)

  простой помощник для получения минимально возможного размера FFT

  **Форма вызова [`pffft_min_fft_size`](../../docs/core_catalog/bindings/math.lm2#L41133):**

  ```lm2
  math\transform\pffft\pffft_min_fft_size(input_transform)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pffft_priv_impl.h:78 (FUNC_MIN_FFT_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-78)

  Источник: [pffft.h:291](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L291) · [pffft.h:292](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L292)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_9e60a93b1dd3493c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_min_fft_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L292)

- [`math\transform\pffft_nearest_transform_size`](../../docs/core_catalog/bindings/math.lm2#L40737)

  определить ближайший действительный размер преобразования (путем грубой силы) - факторизуется в pffft_min_fft_size() с коэффициентами 2, 3, 5.

  **Форма вызова [`pffft_nearest_transform_size`](../../docs/core_catalog/bindings/math.lm2#L40737):**

  ```lm2
  math\transform\pffft\pffft_nearest_transform_size(input_N input_cplx input_higher)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pffft_priv_impl.h:100 (FUNC_NEAREST_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-100)

  Источник: [pffft.h:308](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L308) · [pffft.h:312](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L312)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_f1cd2a169f04671b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_nearest_transform_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L312)

- [`math\transform\pffft_new_setup`](../../docs/core_catalog/bindings/math.lm2#L40721)

  подготовьтесь к выполнению преобразований размера N — возвращаемая structure PFFFT_Setup доступна read-only, поэтому ее можно безопасно использовать несколькими параллельными thread.

  **Форма вызова [`pffft_new_setup`](../../docs/core_catalog/bindings/math.lm2#L40721):**

  ```lm2
  math\transform\pffft\pffft_new_setup(input_N input_transform)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pffft_priv_impl.h:2147 (FUNC_NEW_SETUP)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2147)

  Источник: [pffft.h:129](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L129) · [pffft.h:134](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_c3302ee56493b5a8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_new_setup](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L134)

- [`math\transform\pffft_next_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40644)

  простой помощник для определения следующей степени 2 - без неточных/округлений операций с плавающей запятой

  **Форма вызова [`pffft_next_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40644):**

  ```lm2
  math\transform\pffft\pffft_next_power_of_two(input_N)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pffft_common.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-49)

  Источник: [pffft.h:294](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L294) · [pffft.h:297](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L297)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_59749e9a3e6b7a49).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_next_power_of_two](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L297)

- [`math\transform\pffft_simd_arch`](../../docs/core_catalog/bindings/math.lm2#L41093)

  идентификатор возвращаемой string используемой архитектуры (SSE/NEON/Altivec/..)

  **Форма вызова [`pffft_simd_arch`](../../docs/core_catalog/bindings/math.lm2#L41093):**

  ```lm2
  math\transform\pffft\pffft_simd_arch()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [pffft_priv_impl.h:116 (FUNC_SIMD_ARCH)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-116)

  Источник: [pffft.h:285](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L285) · [pffft.h:286](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L286)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_ac88ada43f30995a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_simd_arch](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L286)

- [`math\transform\pffft_simd_size`](../../docs/core_catalog/bindings/math.lm2#L41102)

  вернуть 4 или 1, была ли включена поддержка инструкций SSE/NEON/Altivec при сборке pffft.c

  **Форма вызова [`pffft_simd_size`](../../docs/core_catalog/bindings/math.lm2#L41102):**

  ```lm2
  math\transform\pffft\pffft_simd_size()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [pffft_priv_impl.h:76 (FUNC_SIMD_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-76)

  Источник: [pffft.h:282](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L282) · [pffft.h:283](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_e894367463387d6e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_simd_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L283)

- [`math\transform\pffft_transform`](../../docs/core_catalog/bindings/math.lm2#L41072)

  Выполните преобразование Фурье. Данные z-домена сохраняются в наиболее эффективном порядке для их обратного преобразования или использования для свертки. Если вам нужно отсортировать его содержимое способом "usual", то есть как array чередующихся комплексных чисел, либо используйте pffft_transform_ordered , либо вызовите pffft_zreorder после прямого БПФ и перед обратным БПФ.

  **Форма вызова [`pffft_transform`](../../docs/core_catalog/bindings/math.lm2#L41072):**

  ```lm2
  math\transform\pffft\pffft_transform(input_setup input_input input_output input_work input_direction)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pffft_priv_impl.h:3026 (FUNC_TRANSFORM_UNORDRD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-3026)

  Источник: [pffft.h:136](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L136) · [pffft.h:169](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_33ae0ce19380a7d3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_transform](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L169)

- [`math\transform\pffft_transform_ordered`](../../docs/core_catalog/bindings/math.lm2#L41083)

  Аналогично pffft_transform, но обеспечивает правильный порядок вывода (чередующиеся комплексные числа). Это похоже на вызов pffft_transform, а затем pffft_zreorder.

  **Форма вызова [`pffft_transform_ordered`](../../docs/core_catalog/bindings/math.lm2#L41083):**

  ```lm2
  math\transform\pffft\pffft_transform_ordered(input_setup input_input input_output input_work input_direction)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pffft_priv_impl.h:3030 (FUNC_TRANSFORM_ORDERED)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-3030)

  Источник: [pffft.h:171](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L171) · [pffft.h:178](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_b49ad375cea68ddd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_transform_ordered](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L178)

- [`math\transform\pffft_zconvert_zp`](../../docs/core_catalog/bindings/math.lm2#L41034)

  Преобразование неупорядоченного результата прямого преобразования PFFFT_REAL (выдаваемого pffft_transform(.., PFFFT_FORWARD))  в форму "zero-phase": мнимые векторные полосы обнуляются, реальные полосы умножаются на 'scaling' и нормализуются на 1/N. Полезно для линейно-фазовых фильтров FIR, Импульсная характеристика сосредоточена в точке t = 0 с левыми отводами, обернутыми до конца блока преобразования: их спектр не имеет мнимых компонентов. 'in' может иметь псевдоним 'out'.

  **Форма вызова [`pffft_zconvert_zp`](../../docs/core_catalog/bindings/math.lm2#L41034):**

  ```lm2
  math\transform\pffft\pffft_zconvert_zp(input_setup input_in input_out input_scaling)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pffft_priv_impl.h:2774 (FUNC_ZCONVERT_ZP)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2774)

  Источник: [pffft.h:236](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L236) · [pffft.h:261](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L261)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_7a606ef8e29c59c0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_zconvert_zp](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L261)

- [`math\transform\pffft_zconvolve`](../../docs/core_catalog/bindings/math.lm2#L40943)

  Выполните умножение частотных составляющих dft_a и dft_b и поместите результат в dft_ab, без накопления и без масштабирования. array должны были быть получены с помощью pffft_transform(.., PFFFT_FORWARD)  и *не* переупорядочены с помощью pffft_zreorder (в противном случае просто выполните операцию самостоятельно, поскольку коэффициенты dft хранятся как чередующиеся комплексные числа).

  **Форма вызова [`pffft_zconvolve`](../../docs/core_catalog/bindings/math.lm2#L40943):**

  ```lm2
  math\transform\pffft\pffft_zconvolve(input_setup input_dft_a input_dft_b input_dft_ab)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pffft_priv_impl.h:2723 (FUNC_ZCONVOLVE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2723)

  Источник: [pffft.h:222](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L222) · [pffft.h:234](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_db5b7a515f1cb600).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_zconvolve](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L234)

- [`math\transform\pffft_zconvolve_accumulate`](../../docs/core_catalog/bindings/math.lm2#L40983)

  Выполните умножение частотных составляющих dft_a и dft_b и накопите их в dft_ab. array должны были быть получены с помощью pffft_transform(.., PFFFT_FORWARD)  и не должны* переупорядочиваться с помощью pffft_zreorder (в противном случае просто выполните операцию самостоятельно, поскольку коэффициенты dft хранятся в виде чередующихся комплексных чисел).

  **Форма вызова [`pffft_zconvolve_accumulate`](../../docs/core_catalog/bindings/math.lm2#L40983):**

  ```lm2
  math\transform\pffft\pffft_zconvolve_accumulate(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pffft_priv_impl.h:2619 (FUNC_ZCONVOLVE_ACCUMULATE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2619)

  Источник: [pffft.h:194](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L194) · [pffft.h:206](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L206)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_b4aee48f806e89dc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_zconvolve_accumulate](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L206)

- [`math\transform\pffft_zconvolve_no_accu`](../../docs/core_catalog/bindings/math.lm2#L41014)

  устаревший синоним для pffft_zconvolve_scale()

  **Форма вызова [`pffft_zconvolve_no_accu`](../../docs/core_catalog/bindings/math.lm2#L41014):**

  ```lm2
  math\transform\pffft\pffft_zconvolve_no_accu(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pffft.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft.c&lang=ru#line-140)

  Источник: [pffft.c:139](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/src/pffft.c#L139) · [pffft.h:277](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_0e75a16e23f8f315).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_zconvolve_no_accu](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L280)

- [`math\transform\pffft_zconvolve_scale`](../../docs/core_catalog/bindings/math.lm2#L40996)

  Выполните умножение частотных составляющих dft_a и dft_b и поместите результат в dft_ab. array должны были быть получены с помощью pffft_transform(.., PFFFT_FORWARD)  и не должны* переупорядочиваться с помощью pffft_zreorder (в противном случае просто выполните операцию самостоятельно, поскольку коэффициенты dft хранятся в виде чередующихся комплексных чисел).

  **Форма вызова [`pffft_zconvolve_scale`](../../docs/core_catalog/bindings/math.lm2#L40996):**

  ```lm2
  math\transform\pffft\pffft_zconvolve_scale(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pffft_priv_impl.h:2671 (FUNC_ZCONVOLVE_SCALE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2671)

  Источник: [pffft.h:208](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L208) · [pffft.h:220](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L220)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_9a3fe418ccbf59b2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_zconvolve_scale](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L220)

- [`math\transform\pffft_zconvolve_zp`](../../docs/core_catalog/bindings/math.lm2#L40962)

  Умножение в частотной области неупорядоченного прямого спектра PFFFT_REAL dft_x со спектром фильтра нулевой фазы dft_hzp, полученным с помощью pffft_zconvert_zp(): dft_ab = dft_x * dft_hzp. . Без накопления. При преобразовании фильтра с использованием масштабирования == 1 конвейер Transform(x, FORWARD) -> zconvolve_zp() -> transform(.., BACKWARD) дает круговую свертку с единичным усилением. Все pointer могут иметь псевдонимы.

  **Форма вызова [`pffft_zconvolve_zp`](../../docs/core_catalog/bindings/math.lm2#L40962):**

  ```lm2
  math\transform\pffft\pffft_zconvolve_zp(input_setup input_dft_x input_dft_hzp input_dft_ab)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pffft_priv_impl.h:2812 (FUNC_ZCONVOLVE_ZP)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2812)

  Источник: [pffft.h:263](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L263) · [pffft.h:275](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L275)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_dad96c7b27d27536).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_zconvolve_zp](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L275)

- [`math\transform\pffft_zreorder`](../../docs/core_catalog/bindings/math.lm2#L41051)

  вызовите pffft_zreorder(.., PFFFT_FORWARD)  после pffft_transform(..., PFFFT_FORWARD) , если вы хотите, чтобы частотные компоненты располагались в правильном порядке "canonical" в виде чередующихся комплексных чисел.

  **Форма вызова [`pffft_zreorder`](../../docs/core_catalog/bindings/math.lm2#L41051):**

  ```lm2
  math\transform\pffft\pffft_zreorder(input_setup input_input input_output input_direction)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pffft_priv_impl.h:2243 (FUNC_ZREORDER)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2243)

  Источник: [pffft.h:180](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L180) · [pffft.h:192](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_83cd2482efaad04e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_zreorder](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L192)

- [`math\transform\pffftd_aligned_free`](../../docs/core_catalog/bindings/math.lm2#L41158)

  **Форма вызова [`pffftd_aligned_free`](../../docs/core_catalog/bindings/math.lm2#L41158):**

  ```lm2
  math\transform\pffft\pffftd_aligned_free(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pffft_common.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-53)

  Источник: [pffft_double.h:314](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L314) · [pffft_common.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pffft/src/pffft_common.c#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_00bd0b300b25ffa7).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_aligned_free](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L314)

- [`math\transform\pffftd_aligned_malloc`](../../docs/core_catalog/bindings/math.lm2#L41210)

  buffer double должны иметь правильное alignment (граница byte 32 на Intel и PowerPC). Эту function можно использовать для получения таких правильно выровненных buffer.

  **Форма вызова [`pffftd_aligned_malloc`](../../docs/core_catalog/bindings/math.lm2#L41210):**

  ```lm2
  math\transform\pffft\pffftd_aligned_malloc(input_nb_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pffft_common.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-52)

  Источник: [pffft_double.h:307](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L307) · [pffft_double.h:312](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L312)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_ba4a1fea26e1dd13).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_aligned_malloc](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L312)

- [`math\transform\pffftd_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L41176)

  **Форма вызова [`pffftd_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L41176):**

  ```lm2
  math\transform\pffft\pffftd_destroy_setup(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pffft_priv_impl.h:2200 (FUNC_DESTROY)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2200)

  Источник: [pffft_double.h:140](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_111168c5ab8ee2d3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_destroy_setup](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L140)

- [`math\transform\pffftd_is_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40650)

  простой помощник для определения степени 2 - возвращает bool

  **Форма вызова [`pffftd_is_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40650):**

  ```lm2
  math\transform\pffft\pffftd_is_power_of_two(input_N)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pffft_common.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-55)

  Источник: [pffft_double.h:303](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L303) · [pffft_double.h:304](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_a99734d03a6e4910).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_is_power_of_two](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L304)

- [`math\transform\pffftd_is_valid_size`](../../docs/core_catalog/bindings/math.lm2#L40695)

  простой помощник для определения допустимого размера N - факторизуется в pffft_min_fft_size() с коэффициентами 2, 3, 5

  **Форма вызова [`pffftd_is_valid_size`](../../docs/core_catalog/bindings/math.lm2#L40695):**

  ```lm2
  math\transform\pffft\pffftd_is_valid_size(input_N input_cplx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pffft_priv_impl.h:91 (FUNC_IS_VALID_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-91)

  Источник: [pffft_double.h:283](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L283) · [pffft_double.h:286](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L286)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_4829caf128e34c20).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_is_valid_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L286)

- [`math\transform\pffftd_min_fft_size`](../../docs/core_catalog/bindings/math.lm2#L41139)

  простой помощник для получения минимально возможного размера FFT

  **Форма вызова [`pffftd_min_fft_size`](../../docs/core_catalog/bindings/math.lm2#L41139):**

  ```lm2
  math\transform\pffft\pffftd_min_fft_size(input_transform)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pffft_priv_impl.h:78 (FUNC_MIN_FFT_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-78)

  Источник: [pffft_double.h:280](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L280) · [pffft_double.h:281](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L281)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_cf0de83186bac8aa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_min_fft_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L281)

- [`math\transform\pffftd_nearest_transform_size`](../../docs/core_catalog/bindings/math.lm2#L40746)

  определить ближайший действительный размер преобразования (путем грубой силы) - факторизуется в pffft_min_fft_size() с коэффициентами 2, 3, 5.

  **Форма вызова [`pffftd_nearest_transform_size`](../../docs/core_catalog/bindings/math.lm2#L40746):**

  ```lm2
  math\transform\pffft\pffftd_nearest_transform_size(input_N input_cplx input_higher)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pffft_priv_impl.h:100 (FUNC_NEAREST_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-100)

  Источник: [pffft_double.h:288](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L288) · [pffft_double.h:292](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L292)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_584b5da861efd983).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_nearest_transform_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L292)

- [`math\transform\pffftd_new_setup`](../../docs/core_catalog/bindings/math.lm2#L40708)

  подготовьтесь к выполнению преобразований размера N — возвращаемая structure PFFFTD_Setup доступна read-only, поэтому ее можно безопасно использовать несколькими параллельными thread.

  **Форма вызова [`pffftd_new_setup`](../../docs/core_catalog/bindings/math.lm2#L40708):**

  ```lm2
  math\transform\pffft\pffftd_new_setup(input_N input_transform)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pffft_priv_impl.h:2147 (FUNC_NEW_SETUP)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2147)

  Источник: [pffft_double.h:134](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L134) · [pffft_double.h:139](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_ea58aafe997c0eef).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_new_setup](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L139)

- [`math\transform\pffftd_next_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40656)

  простой помощник для определения следующей степени 2 - без неточных/округлений операций с плавающей запятой

  **Форма вызова [`pffftd_next_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40656):**

  ```lm2
  math\transform\pffft\pffftd_next_power_of_two(input_N)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pffft_common.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-54)

  Источник: [pffft_double.h:297](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L297) · [pffft_double.h:300](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L300)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_7485ae620a95019d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_next_power_of_two](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L300)

- [`math\transform\pffftd_simd_arch`](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_781b5fb639d7cc5f)

  идентификатор возвращаемой string используемой архитектуры (AVX/..)

  **Форма вызова `pffftd_simd_arch`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация в заголовке:** [pffft_priv_impl.h:116 (FUNC_SIMD_ARCH)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-116)

  Источник: [pffft_double.h:277](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L277) · [pffft_double.h:278](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_781b5fb639d7cc5f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_simd_arch](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L278)

- [`math\transform\pffftd_simd_size`](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_08308df63450de47)

  вернуть 4 или 1, была ли включена поддержка инструкций AVX при сборке pffft-double.c

  **Форма вызова `pffftd_simd_size`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация в заголовке:** [pffft_priv_impl.h:76 (FUNC_SIMD_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-76)

  Источник: [pffft_double.h:274](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L274) · [pffft_double.h:275](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L275)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_08308df63450de47).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_simd_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L275)

- [`math\transform\pffftd_transform`](../../docs/core_catalog/bindings/math.lm2#L40913)

  Выполните преобразование Фурье. Данные z-домена сохраняются в наиболее эффективном порядке для их обратного преобразования или использования для свертки. Если вам нужно отсортировать его содержимое способом "usual", то есть как array чередующихся комплексных чисел, либо используйте pffft_transform_ordered , либо вызовите pffft_zreorder после прямого БПФ и перед обратным БПФ.

  **Форма вызова [`pffftd_transform`](../../docs/core_catalog/bindings/math.lm2#L40913):**

  ```lm2
  math\transform\pffft\pffftd_transform(input_setup input_input input_output input_work input_direction)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pffft_priv_impl.h:3026 (FUNC_TRANSFORM_UNORDRD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-3026)

  Источник: [pffft_double.h:141](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L141) · [pffft_double.h:161](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_5362253430a56a22).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_transform](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L161)

- [`math\transform\pffftd_transform_ordered`](../../docs/core_catalog/bindings/math.lm2#L40924)

  Аналогично pffft_transform, но обеспечивает правильный порядок вывода (чередующиеся комплексные числа). Это похоже на вызов pffft_transform, а затем pffft_zreorder.

  **Форма вызова [`pffftd_transform_ordered`](../../docs/core_catalog/bindings/math.lm2#L40924):**

  ```lm2
  math\transform\pffft\pffftd_transform_ordered(input_setup input_input input_output input_work input_direction)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pffft_priv_impl.h:3030 (FUNC_TRANSFORM_ORDERED)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-3030)

  Источник: [pffft_double.h:163](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L163) · [pffft_double.h:170](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_a8d6ae5f8030bab3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_transform_ordered](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L170)

- [`math\transform\pffftd_zconvert_zp`](../../docs/core_catalog/bindings/math.lm2#L40875)

  Преобразование неупорядоченного результата прямого преобразования PFFFT_REAL (выдаваемого pffftd_transform(.., PFFFT_FORWARD))  в форму "zero-phase": мнимые векторные полосы обнуляются, реальные полосы умножаются на 'scaling' и нормализуются на 1/N. Полезно для линейно-фазовых фильтров FIR, Импульсная характеристика сосредоточена в точке t = 0 с левыми отводами, обернутыми до конца блока преобразования: их спектр не имеет мнимых компонентов. 'in' может иметь псевдоним 'out'.

  **Форма вызова [`pffftd_zconvert_zp`](../../docs/core_catalog/bindings/math.lm2#L40875):**

  ```lm2
  math\transform\pffft\pffftd_zconvert_zp(input_setup input_in input_out input_scaling)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pffft_priv_impl.h:2774 (FUNC_ZCONVERT_ZP)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2774)

  Источник: [pffft_double.h:228](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L228) · [pffft_double.h:253](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L253)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_cfd896b40ad5fd76).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_zconvert_zp](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L253)

- [`math\transform\pffftd_zconvolve`](../../docs/core_catalog/bindings/math.lm2#L40784)

  Выполните умножение частотных составляющих dft_a и dft_b и поместите результат в dft_ab, без накопления и без масштабирования. array должны были быть получены с помощью pffft_transform(.., PFFFT_FORWARD)  и *не* переупорядочены с помощью pffft_zreorder (в противном случае просто выполните операцию самостоятельно, поскольку коэффициенты dft хранятся как чередующиеся комплексные числа).

  **Форма вызова [`pffftd_zconvolve`](../../docs/core_catalog/bindings/math.lm2#L40784):**

  ```lm2
  math\transform\pffft\pffftd_zconvolve(input_setup input_dft_a input_dft_b input_dft_ab)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pffft_priv_impl.h:2723 (FUNC_ZCONVOLVE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2723)

  Источник: [pffft_double.h:214](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L214) · [pffft_double.h:226](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L226)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_5da5784b4b91239c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_zconvolve](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L226)

- [`math\transform\pffftd_zconvolve_accumulate`](../../docs/core_catalog/bindings/math.lm2#L40824)

  Выполните умножение частотных составляющих dft_a и dft_b и накопите их в dft_ab. array должны были быть получены с помощью pffft_transform(.., PFFFT_FORWARD)  и не должны* переупорядочиваться с помощью pffft_zreorder (в противном случае просто выполните операцию самостоятельно, поскольку коэффициенты dft хранятся в виде чередующихся комплексных чисел).

  **Форма вызова [`pffftd_zconvolve_accumulate`](../../docs/core_catalog/bindings/math.lm2#L40824):**

  ```lm2
  math\transform\pffft\pffftd_zconvolve_accumulate(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pffft_priv_impl.h:2619 (FUNC_ZCONVOLVE_ACCUMULATE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2619)

  Источник: [pffft_double.h:186](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L186) · [pffft_double.h:198](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_d6952572548f3dd4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_zconvolve_accumulate](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L198)

- [`math\transform\pffftd_zconvolve_no_accu`](../../docs/core_catalog/bindings/math.lm2#L40855)

  устаревший синоним для pffftd_zconvolve_scale()

  **Форма вызова [`pffftd_zconvolve_no_accu`](../../docs/core_catalog/bindings/math.lm2#L40855):**

  ```lm2
  math\transform\pffft\pffftd_zconvolve_no_accu(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pffft_double.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_double.c&lang=ru#line-151)

  Источник: [pffft_double.c:150](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/src/pffft_double.c#L150) · [pffft_double.h:269](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L269)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_cf0edb3ec8e6e267).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_zconvolve_no_accu](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L272)

- [`math\transform\pffftd_zconvolve_scale`](../../docs/core_catalog/bindings/math.lm2#L40837)

  Выполните умножение частотных составляющих dft_a и dft_b и поместите результат в dft_ab. array должны были быть получены с помощью pffft_transform(.., PFFFT_FORWARD)  и не должны* переупорядочиваться с помощью pffft_zreorder (в противном случае просто выполните операцию самостоятельно, поскольку коэффициенты dft хранятся в виде чередующихся комплексных чисел).

  **Форма вызова [`pffftd_zconvolve_scale`](../../docs/core_catalog/bindings/math.lm2#L40837):**

  ```lm2
  math\transform\pffft\pffftd_zconvolve_scale(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pffft_priv_impl.h:2671 (FUNC_ZCONVOLVE_SCALE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2671)

  Источник: [pffft_double.h:200](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L200) · [pffft_double.h:212](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L212)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_abc7542406b96db3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_zconvolve_scale](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L212)

- [`math\transform\pffftd_zconvolve_zp`](../../docs/core_catalog/bindings/math.lm2#L40803)

  Умножение в частотной области неупорядоченного прямого спектра PFFFT_REAL dft_x со спектром фильтра нулевой фазы dft_hzp, полученным с помощью pffftd_zconvert_zp(): dft_ab = dft_x * dft_hzp. , без накопления. При преобразовании фильтра с использованием масштабирования == 1 конвейер pffftd_transform(x, FORWARD) -> zconvolve_zp() -> pffftd_transform(.., BACKWARD)  обеспечивает круговую свертку с единичным усилением. Все pointer могут иметь псевдонимы.

  **Форма вызова [`pffftd_zconvolve_zp`](../../docs/core_catalog/bindings/math.lm2#L40803):**

  ```lm2
  math\transform\pffft\pffftd_zconvolve_zp(input_setup input_dft_x input_dft_hzp input_dft_ab)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pffft_priv_impl.h:2812 (FUNC_ZCONVOLVE_ZP)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2812)

  Источник: [pffft_double.h:255](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L255) · [pffft_double.h:267](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_a1632329012c18dc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_zconvolve_zp](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L267)

- [`math\transform\pffftd_zreorder`](../../docs/core_catalog/bindings/math.lm2#L40892)

  вызовите pffft_zreorder(.., PFFFT_FORWARD)  после pffft_transform(..., PFFFT_FORWARD) , если вы хотите, чтобы частотные компоненты располагались в правильном порядке "canonical" в виде чередующихся комплексных чисел.

  **Форма вызова [`pffftd_zreorder`](../../docs/core_catalog/bindings/math.lm2#L40892):**

  ```lm2
  math\transform\pffft\pffftd_zreorder(input_setup input_input input_output input_direction)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pffft_priv_impl.h:2243 (FUNC_ZREORDER)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2243)

  Источник: [pffft_double.h:172](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L172) · [pffft_double.h:184](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L184)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#method-capi_6d8f51fef65e0cd6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_zreorder](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L184)

<a id="example-capi_4488a19c73e22051"></a>
### Пример: `math\transform\kiss_fft_next_fast_size`

Округление длины преобразования вверх до ближайшего числа, которое раскладывается только на множители 2, 3 и 5.

```lm2
Examples:
    usage:
        int: n 17
        return: int
        run:
            return: math\transform\kiss_fft_next_fast_size(n)
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_base_kissfft\Examples\usage\run()
```

Проверка ожидает нативный результат: `18`.

[Пример LMX](../../docs/core_catalog/bindings/base_kissfft.help.lm2#L42) · [Проверка LMX](../../docs/core_catalog/bindings/base_kissfft.help.lm2#L54)

Статус исполнения проверок: `NOT_RUN`.

В исходниках проверок заданы следующие варианты:

| Аргументы | Результат |
| --- | --- |
| `17` | `18` |
| `30` | `30` |

<a id="example-capi_59749e9a3e6b7a49"></a>
### Шаблон вызова: `math\transform\pffft_next_power_of_two`

Округление требуемой рабочей длины 17 вверх до следующей степени двух.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        int: N
        return: int
        run:
            return: math\transform\pffft_next_power_of_two(N)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `N` | `17` — A positive input length well within the signed int range. |

Условия этого примера:

- This helper only rounds to a power of two. Before constructing a transform, still check the selected real/complex transform's supported minimum length and factorization.

Проверка ожидает нативный результат: `32`.

[Пример LMX](../../docs/core_catalog/bindings/numeric_extra_pffft.help.lm2#L48) · [Проверка LMX](../../docs/core_catalog/bindings/numeric_extra_pffft.help.lm2#L61)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-wavelets"></a>
## Wavelet-преобразования

| Аргументы | Назначение и использование |
| --- | --- |
| `wt`, `object` | Подготовленный объект wavelet-преобразования с параметрами разложения. |
| `inp`, `oup`, `wavecoeff` | Входной сигнал, выход восстановленного сигнала и коэффициенты разложения. |
| `siglength`, `N`, `J` | Число отсчётов сигнала и число уровней разложения. |
| `ext`, `extension`, `dwtop` | Способ продолжения границ и вариант вычисления DWT. |
| `dt`, `s0`, `dj` | Шаг исходного сигнала, начальный масштаб и шаг по масштабам CWT. |

- [`math\transform\cwt`](../../docs/core_catalog/bindings/math.lm2#L41444)

  **Форма вызова [`cwt`](../../docs/core_catalog/bindings/math.lm2#L41444):**

  ```lm2
  math\transform\wavelib\cwt(input_wt input_inp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:1569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1569)

  Источник: [wavelib.h:265](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_d675fb6f8a0a8996).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: cwt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L265)

- [`math\transform\cwt_free`](../../docs/core_catalog/bindings/math.lm2#L41332)

  **Форма вызова [`cwt_free`](../../docs/core_catalog/bindings/math.lm2#L41332):**

  ```lm2
  math\transform\wavelib\cwt_free(input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4280)

  Источник: [wavelib.h:307](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L307)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_bc0457d07f3f13ac).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: cwt_free](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L307)

- [`math\transform\cwt_init`](../../docs/core_catalog/bindings/math.lm2#L41433)

  **Форма вызова [`cwt_init`](../../docs/core_catalog/bindings/math.lm2#L41433):**

  ```lm2
  math\transform\wavelib\cwt_init(input_wave input_param input_siglength input_dt input_J)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-274)

  Источник: [wavelib.h:169](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_de5b76bbc2a5a5df).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: cwt_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L169)

- [`math\transform\cwt_summary`](../../docs/core_catalog/bindings/math.lm2#L41340)

  **Форма вызова [`cwt_summary`](../../docs/core_catalog/bindings/math.lm2#L41340):**

  ```lm2
  math\transform\wavelib\cwt_summary(input_wt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:4199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4199)

  Источник: [wavelib.h:295](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L295)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_a89e9ec527fed634).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: cwt_summary](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L295)

- [`math\transform\dwt`](../../docs/core_catalog/bindings/math.lm2#L41768)

  **Форма вызова [`dwt`](../../docs/core_catalog/bindings/math.lm2#L41768):**

  ```lm2
  math\transform\wavelib\dwt(input_wt input_inp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-728)

  Источник: [wavelib.h:215](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_895eada2929b4390).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: dwt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L215)

- [`math\transform\dwt2`](../../docs/core_catalog/bindings/math.lm2#L41672)

  **Форма вызова [`dwt2`](../../docs/core_catalog/bindings/math.lm2#L41672):**

  ```lm2
  math\transform\wavelib\dwt2(input_wt input_inp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:3362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3362)

  Источник: [wavelib.h:271](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L271)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_91055192f2ec3460).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: dwt2](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L271)

- [`math\transform\getCWTScaleLength`](../../docs/core_catalog/bindings/math.lm2#L41380)

  **Пример LMX:**

  ```lm2
  math\transform\wavelib\getCWTScaleLength(8)
  ```

  Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 4. Пример не запускался (NOT_RUN).

  **Форма вызова [`getCWTScaleLength`](../../docs/core_catalog/bindings/math.lm2#L41380):**

  ```lm2
  math\transform\wavelib\getCWTScaleLength(input_N)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:1506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1506)

  Источник: [wavelib.h:269](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L269)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_083f8084ae837c48).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: getCWTScaleLength](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L269)

- [`math\transform\getDWTRecCoeff`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_0c1d0e18a62c03e8)

  **Форма вызова `getDWTRecCoeff`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [wauxlib.h:49](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_0c1d0e18a62c03e8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\icwt`](../../docs/core_catalog/bindings/math.lm2#L41500)

  **Форма вызова [`icwt`](../../docs/core_catalog/bindings/math.lm2#L41500):**

  ```lm2
  math\transform\wavelib\icwt(input_wt input_cwtop)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1601)

  Источник: [wavelib.h:267](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_d6cd8b2ded2a6820).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: icwt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L267)

- [`math\transform\idwt`](../../docs/core_catalog/bindings/math.lm2#L41791)

  **Форма вызова [`idwt`](../../docs/core_catalog/bindings/math.lm2#L41791):**

  ```lm2
  math\transform\wavelib\idwt(input_wt input_dwtop)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:1677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1677)

  Источник: [wavelib.h:217](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_5279029d14eeb6b2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: idwt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L217)

- [`math\transform\idwt2`](../../docs/core_catalog/bindings/math.lm2#L41717)

  **Форма вызова [`idwt2`](../../docs/core_catalog/bindings/math.lm2#L41717):**

  ```lm2
  math\transform\wavelib\idwt2(input_wt input_wavecoeff input_oup)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:3509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3509)

  Источник: [wavelib.h:273](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L273)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_f4b9fc531a026ab8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: idwt2](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L273)

- [`math\transform\imodwt`](../../docs/core_catalog/bindings/math.lm2#L41797)

  **Форма вызова [`imodwt`](../../docs/core_catalog/bindings/math.lm2#L41797):**

  ```lm2
  math\transform\wavelib\imodwt(input_wt input_dwtop)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:3250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3250)

  Источник: [wavelib.h:235](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_a8e56604ba74221f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: imodwt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L235)

- [`math\transform\imodwt2`](../../docs/core_catalog/bindings/math.lm2#L41724)

  **Форма вызова [`imodwt2`](../../docs/core_catalog/bindings/math.lm2#L41724):**

  ```lm2
  math\transform\wavelib\imodwt2(input_wt input_wavecoeff input_oup)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:3940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3940)

  Источник: [wavelib.h:281](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L281)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_eb8b5adcab67359f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: imodwt2](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L281)

- [`math\transform\modwt`](../../docs/core_catalog/bindings/math.lm2#L41774)

  **Форма вызова [`modwt`](../../docs/core_catalog/bindings/math.lm2#L41774):**

  ```lm2
  math\transform\wavelib\modwt(input_wt input_inp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:2852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-2852)

  Источник: [wavelib.h:233](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_4cbfdb077a9212a6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: modwt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L233)

- [`math\transform\modwt2`](../../docs/core_catalog/bindings/math.lm2#L41678)

  **Форма вызова [`modwt2`](../../docs/core_catalog/bindings/math.lm2#L41678):**

  ```lm2
  math\transform\wavelib\modwt2(input_wt input_inp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:3852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3852)

  Источник: [wavelib.h:279](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L279)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_93500a763908665b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: modwt2](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L279)

- [`math\transform\modwtshrink`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_b0e045fa22c4dbad)

  **Форма вызова `modwtshrink`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [wauxlib.h:35](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_b0e045fa22c4dbad).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\setCWTPadding`](../../docs/core_catalog/bindings/math.lm2#L41489)

  **Форма вызова [`setCWTPadding`](../../docs/core_catalog/bindings/math.lm2#L41489):**

  ```lm2
  math\transform\wavelib\setCWTPadding(input_wt input_pad)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:1560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1560)

  Источник: [wavelib.h:263](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L263)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_6480121d76a261bc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: setCWTPadding](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L263)

- [`math\transform\setCWTScaleVector`](../../docs/core_catalog/bindings/math.lm2#L41461)

  **Форма вызова [`setCWTScaleVector`](../../docs/core_catalog/bindings/math.lm2#L41461):**

  ```lm2
  math\transform\wavelib\setCWTScaleVector(input_wt input_scale input_J input_s0 input_dj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:1544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1544)

  Источник: [wavelib.h:261](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L261)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_2b8053aa691877ca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: setCWTScaleVector](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L261)

- [`math\transform\setCWTScales`](../../docs/core_catalog/bindings/math.lm2#L41478)

  **Форма вызова [`setCWTScales`](../../docs/core_catalog/bindings/math.lm2#L41478):**

  ```lm2
  math\transform\wavelib\setCWTScales(input_wt input_s0 input_dj input_type input_power)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1518)

  Источник: [wavelib.h:259](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L259)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_4fc875d5f0ca72b6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: setCWTScales](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L259)

- [`math\transform\setDWT2Extension`](../../docs/core_catalog/bindings/math.lm2#L41660)

  **Форма вызова [`setDWT2Extension`](../../docs/core_catalog/bindings/math.lm2#L41660):**

  ```lm2
  math\transform\wavelib\setDWT2Extension(input_wt input_extension)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:3303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3303)

  Источник: [wavelib.h:245](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L245)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_a96fe56d3993c3d2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: setDWT2Extension](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L245)

- [`math\transform\setDWTExtension`](../../docs/core_catalog/bindings/math.lm2#L41757)

  **Форма вызова [`setDWTExtension`](../../docs/core_catalog/bindings/math.lm2#L41757):**

  ```lm2
  math\transform\wavelib\setDWTExtension(input_wt input_extension)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:3264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3264)

  Источник: [wavelib.h:239](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L239)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_b82e62778c552dbe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: setDWTExtension](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L239)

<a id="example-capi_083f8084ae837c48"></a>
### Пример: `math\transform\getCWTScaleLength`

Вычисление стандартного числа масштабов CWT для восьми входных отсчётов.

```lm2
Examples:
    usage:
        int: N 8
        return: int
        run:
            return: math\transform\getCWTScaleLength(N)
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_base_wavelib\Examples\usage\run()
```

Проверка ожидает нативный результат: `4`.

[Пример LMX](../../docs/core_catalog/bindings/base_wavelib.help.lm2#L42) · [Проверка LMX](../../docs/core_catalog/bindings/base_wavelib.help.lm2#L54)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-plans"></a>
## Планы, размеры и рабочая память

План и рабочие буферы создаются для выбранного размера и формата. Проверка допустимой длины и выбор следующего подходящего размера предшествуют выделению памяти.

| Аргументы | Назначение и использование |
| --- | --- |
| `wt`, `obj`, `object` | Объект плана, настройки которого читаются/меняются или память освобождается. |
| `wname`, `wave`, `method`, `extension`, `J`, `siglength`, `N` | Wavelet, метод, продолжение границ, уровни разложения и длина сигнала. |
| `inp`, `signal`, `X`, `Y`, `wavecoeffs`, `coeffs`, `rows` | Сигнал или матрица входных данных и коэффициенты; `rows` задаёт число строк двумерного случая. |
| `denoised`, `thresh`, `level` | Выходной сигнал после удаления шума, способ порога и выбранный уровень. |

- [`math\transform\conv_init`](../../docs/core_catalog/bindings/math.lm2#L41391)

  **Форма вызова [`conv_init`](../../docs/core_catalog/bindings/math.lm2#L41391):**

  ```lm2
  math\transform\wavelib\conv_init(input_N input_L)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [conv.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fconv.c&lang=ru#line-55)

  Источник: [wavelib.h:74](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_211e472aa0d2e50a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: conv_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L74)

- [`math\transform\denoise`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_d610d69a996555e0)

  **Форма вызова `denoise`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [wauxlib.h:37](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_d610d69a996555e0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\denoise_free`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_9642732f986c3705)

  **Форма вызова `denoise_free`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [wauxlib.h:47](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_9642732f986c3705).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\denoise_init`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_db1209f59b05c66c)

  **Форма вызова `denoise_init`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [wauxlib.h:15](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_db1209f59b05c66c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\dispWT2Coeffs`](../../docs/core_catalog/bindings/math.lm2#L41513)

  **Форма вызова [`dispWT2Coeffs`](../../docs/core_catalog/bindings/math.lm2#L41513):**

  ```lm2
  math\transform\wavelib\dispWT2Coeffs(input_A input_row input_col)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:4047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4047)

  Источник: [wavelib.h:285](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_f6555ebbfb3adab5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: dispWT2Coeffs](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L285)

- [`math\transform\dwpt`](../../docs/core_catalog/bindings/math.lm2#L41609)

  **Форма вызова [`dwpt`](../../docs/core_catalog/bindings/math.lm2#L41609):**

  ```lm2
  math\transform\wavelib\dwpt(input_wt input_inp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1150)

  Источник: [wavelib.h:223](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_43f032a6b968a7fa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: dwpt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L223)

- [`math\transform\getDWPTCoeffs`](../../docs/core_catalog/bindings/math.lm2#L41638)

  **Форма вызова [`getDWPTCoeffs`](../../docs/core_catalog/bindings/math.lm2#L41638):**

  ```lm2
  math\transform\wavelib\getDWPTCoeffs(input_wt input_X input_Y input_coeffs input_N)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:1455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1455)

  Источник: [wavelib.h:257](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L257)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_e570752fc1ab069e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: getDWPTCoeffs](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L257)

- [`math\transform\getDWPTNodelength`](../../docs/core_catalog/bindings/math.lm2#L41621)

  **Форма вызова [`getDWPTNodelength`](../../docs/core_catalog/bindings/math.lm2#L41621):**

  ```lm2
  math\transform\wavelib\getDWPTNodelength(input_wt input_X)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:1400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1400)

  Источник: [wavelib.h:255](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L255)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_4a1f3d25be4691a1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: getDWPTNodelength](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L255)

- [`math\transform\getDWTmra`](../../docs/core_catalog/bindings/math.lm2#L41818)

  **Форма вызова [`getDWTmra`](../../docs/core_catalog/bindings/math.lm2#L41818):**

  ```lm2
  math\transform\wavelib\getDWTmra(input_wt input_wavecoeffs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-986)

  Источник: [wavelib.h:219](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L219) · [wavelib.c:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/wavelib/src/wavelib.c#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_868cb5a788edd286).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: getDWTmra](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L219)

- [`math\transform\getMODWTmra`](../../docs/core_catalog/bindings/math.lm2#L41824)

  **Форма вызова [`getMODWTmra`](../../docs/core_catalog/bindings/math.lm2#L41824):**

  ```lm2
  math\transform\wavelib\getMODWTmra(input_wt input_wavecoeffs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:2943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-2943)

  Источник: [wavelib.h:237](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L237) · [wavelib.c:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/wavelib/src/wavelib.c#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_4e368fa64c89e437).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: getMODWTmra](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L237)

- [`math\transform\getSWTmra`](../../docs/core_catalog/bindings/math.lm2#L41830)

  **Форма вызова [`getSWTmra`](../../docs/core_catalog/bindings/math.lm2#L41830):**

  ```lm2
  math\transform\wavelib\getSWTmra(input_wt input_wavecoeffs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:2468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-2468)

  Источник: [wavelib.h:231](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L231) · [wavelib.c:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/wavelib/src/wavelib.c#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_b2f5e120252935c9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: getSWTmra](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L231)

- [`math\transform\getWT2Coeffs`](../../docs/core_catalog/bindings/math.lm2#L41704)

  **Форма вызова [`getWT2Coeffs`](../../docs/core_catalog/bindings/math.lm2#L41704):**

  ```lm2
  math\transform\wavelib\getWT2Coeffs(input_wt input_wcoeffs input_level input_type input_rows input_cols)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:4001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4001)

  Источник: [wavelib.h:283](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_7decb97f79f1ddb0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: getWT2Coeffs](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L283)

- [`math\transform\getWTREECoeffs`](../../docs/core_catalog/bindings/math.lm2#L41881)

  **Форма вызова [`getWTREECoeffs`](../../docs/core_catalog/bindings/math.lm2#L41881):**

  ```lm2
  math\transform\wavelib\getWTREECoeffs(input_wt input_X input_Y input_coeffs input_N)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:1416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1416)

  Источник: [wavelib.h:253](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L253)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_60ebd134b37cc450).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: getWTREECoeffs](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L253)

- [`math\transform\getWTREENodelength`](../../docs/core_catalog/bindings/math.lm2#L41864)

  **Форма вызова [`getWTREENodelength`](../../docs/core_catalog/bindings/math.lm2#L41864):**

  ```lm2
  math\transform\wavelib\getWTREENodelength(input_wt input_X)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1384)

  Источник: [wavelib.h:251](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L251)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_beeaeb65e382cfa3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: getWTREENodelength](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L251)

- [`math\transform\idwpt`](../../docs/core_catalog/bindings/math.lm2#L41649)

  **Форма вызова [`idwpt`](../../docs/core_catalog/bindings/math.lm2#L41649):**

  ```lm2
  math\transform\wavelib\idwpt(input_wt input_dwtop)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:1894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1894)

  Источник: [wavelib.h:225](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L225)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_9db07e5a0b125fec).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: idwpt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L225)

- [`math\transform\iswt`](../../docs/core_catalog/bindings/math.lm2#L41807)

  **Форма вызова [`iswt`](../../docs/core_catalog/bindings/math.lm2#L41807):**

  ```lm2
  math\transform\wavelib\iswt(input_wt input_swtop)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:2490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-2490)

  Источник: [wavelib.h:229](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L229)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_d5e7efd9b40849da).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: iswt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L229)

- [`math\transform\iswt2`](../../docs/core_catalog/bindings/math.lm2#L41736)

  **Форма вызова [`iswt2`](../../docs/core_catalog/bindings/math.lm2#L41736):**

  ```lm2
  math\transform\wavelib\iswt2(input_wt input_wavecoeffs input_oup)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:3764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3764)

  Источник: [wavelib.h:277](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_5f9fa70e79c28176).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: iswt2](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L277)

- [`math\transform\kfc_cleanup`](../../docs/core_catalog/bindings/math.lm2#L40539)

  освободить все кэшированные object

  **Форма вызова [`kfc_cleanup`](../../docs/core_catalog/bindings/math.lm2#L40539):**

  ```lm2
  math\transform\kissfft\kfc_cleanup()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [kfc.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.c&lang=ru#line-63)

  Источник: [kfc.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L47) · [kfc.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/base_kissfft.ru.md#method-capi_99508543c44899a0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\mad`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_953e0b2b1aed8f89)

  **Форма вызова `mad`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [wauxlib.h:52](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_953e0b2b1aed8f89).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\setDWPTEntropy`](../../docs/core_catalog/bindings/math.lm2#L41598)

  **Форма вызова [`setDWPTEntropy`](../../docs/core_catalog/bindings/math.lm2#L41598):**

  ```lm2
  math\transform\wavelib\setDWPTEntropy(input_wt input_entropy input_eparam)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:3328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3328)

  Источник: [wavelib.h:247](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_a065b04b72bbe16a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: setDWPTEntropy](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L247)

- [`math\transform\setDWPTExtension`](../../docs/core_catalog/bindings/math.lm2#L41585)

  **Форма вызова [`setDWPTExtension`](../../docs/core_catalog/bindings/math.lm2#L41585):**

  ```lm2
  math\transform\wavelib\setDWPTExtension(input_wt input_extension)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:3290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3290)

  Источник: [wavelib.h:243](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_4c62ac78d2aa3162).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: setDWPTExtension](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L243)

- [`math\transform\setDenoiseMethod`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_48c76368f5cc260a)

  **Форма вызова `setDenoiseMethod`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [wauxlib.h:39](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_48c76368f5cc260a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\setDenoiseParameters`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_91b5dfa30ee38f07)

  **Форма вызова `setDenoiseParameters`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [wauxlib.h:45](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_91b5dfa30ee38f07).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\setDenoiseWTExtension`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4c3dca67b4a11b16)

  **Форма вызова `setDenoiseWTExtension`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [wauxlib.h:43](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_4c3dca67b4a11b16).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\setDenoiseWTMethod`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4590f3bda001078f)

  **Форма вызова `setDenoiseWTMethod`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [wauxlib.h:41](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_4590f3bda001078f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\setWTConv`](../../docs/core_catalog/bindings/math.lm2#L41747)

  **Форма вызова [`setWTConv`](../../docs/core_catalog/bindings/math.lm2#L41747):**

  ```lm2
  math\transform\wavelib\setWTConv(input_wt input_cmethod)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:3349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3349)

  Источник: [wavelib.h:249](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_e417438a54aed4ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: setWTConv](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L249)

- [`math\transform\setWTREEExtension`](../../docs/core_catalog/bindings/math.lm2#L41841)

  **Форма вызова [`setWTREEExtension`](../../docs/core_catalog/bindings/math.lm2#L41841):**

  ```lm2
  math\transform\wavelib\setWTREEExtension(input_wt input_extension)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:3277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3277)

  Источник: [wavelib.h:241](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_d7beeea8e21e2cf4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: setWTREEExtension](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L241)

- [`math\transform\sureshrink`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_b628ba5f93808aad)

  **Форма вызова `sureshrink`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [wauxlib.h:33](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_b628ba5f93808aad).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\swt`](../../docs/core_catalog/bindings/math.lm2#L41780)

  **Форма вызова [`swt`](../../docs/core_catalog/bindings/math.lm2#L41780):**

  ```lm2
  math\transform\wavelib\swt(input_wt input_inp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:2311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-2311)

  Источник: [wavelib.h:227](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_b772e5a05fcfeb27).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: swt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L227)

- [`math\transform\swt2`](../../docs/core_catalog/bindings/math.lm2#L41684)

  **Форма вызова [`swt2`](../../docs/core_catalog/bindings/math.lm2#L41684):**

  ```lm2
  math\transform\wavelib\swt2(input_wt input_inp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:3684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3684)

  Источник: [wavelib.h:275](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L275)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_9c91e9acabef4a4c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: swt2](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L275)

- [`math\transform\visushrink`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_70adcb569b4fe9bf)

  **Форма вызова `visushrink`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [wauxlib.h:31](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_70adcb569b4fe9bf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\wave_free`](../../docs/core_catalog/bindings/math.lm2#L41908)

  **Форма вызова [`wave_free`](../../docs/core_catalog/bindings/math.lm2#L41908):**

  ```lm2
  math\transform\wavelib\wave_free(input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:4264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4264)

  Источник: [wavelib.h:299](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L299)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_a03d2a1a7379fb65).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wave_free](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L299)

- [`math\transform\wave_init`](../../docs/core_catalog/bindings/math.lm2#L41303)

  **Форма вызова [`wave_init`](../../docs/core_catalog/bindings/math.lm2#L41303):**

  ```lm2
  math\transform\wavelib\wave_init(input_wname)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-14)

  Источник: [wavelib.h:29](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_32b928228bb44578).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wave_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L29)

- [`math\transform\wave_summary`](../../docs/core_catalog/bindings/math.lm2#L41900)

  **Форма вызова [`wave_summary`](../../docs/core_catalog/bindings/math.lm2#L41900):**

  ```lm2
  math\transform\wavelib\wave_summary(input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:4060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4060)

  Источник: [wavelib.h:287](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L287)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_8769c93ac9a85ba3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wave_summary](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L287)

- [`math\transform\wpt_free`](../../docs/core_catalog/bindings/math.lm2#L41927)

  **Форма вызова [`wpt_free`](../../docs/core_catalog/bindings/math.lm2#L41927):**

  ```lm2
  math\transform\wavelib\wpt_free(input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:4276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4276)

  Источник: [wavelib.h:305](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L305)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_163639cb77e47a2a).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wpt_free](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L305)

- [`math\transform\wpt_init`](../../docs/core_catalog/bindings/math.lm2#L41561)

  **Форма вызова [`wpt_init`](../../docs/core_catalog/bindings/math.lm2#L41561):**

  ```lm2
  math\transform\wavelib\wpt_init(input_wave input_siglength input_J)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-198)

  Источник: [wavelib.h:139](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_6b5751ec676b5fc7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wpt_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L139)

- [`math\transform\wpt_summary`](../../docs/core_catalog/bindings/math.lm2#L41935)

  **Форма вызова [`wpt_summary`](../../docs/core_catalog/bindings/math.lm2#L41935):**

  ```lm2
  math\transform\wavelib\wpt_summary(input_wt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:4158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4158)

  Источник: [wavelib.h:293](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L293)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_acd1d5ad4a3e735e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wpt_summary](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L293)

- [`math\transform\wt2_free`](../../docs/core_catalog/bindings/math.lm2#L41954)

  **Форма вызова [`wt2_free`](../../docs/core_catalog/bindings/math.lm2#L41954):**

  ```lm2
  math\transform\wavelib\wt2_free(input_wt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:4284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4284)

  Источник: [wavelib.h:309](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L309)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_496716d982e9e6dc).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wt2_free](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L309)

- [`math\transform\wt2_init`](../../docs/core_catalog/bindings/math.lm2#L41547)

  **Форма вызова [`wt2_init`](../../docs/core_catalog/bindings/math.lm2#L41547):**

  ```lm2
  math\transform\wavelib\wt2_init(input_wave input_method input_rows input_cols input_J)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-369)

  Источник: [wavelib.h:196](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L196)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_e417b9633363c89d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wt2_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L196)

- [`math\transform\wt2_summary`](../../docs/core_catalog/bindings/math.lm2#L41959)

  **Форма вызова [`wt2_summary`](../../docs/core_catalog/bindings/math.lm2#L41959):**

  ```lm2
  math\transform\wavelib\wt2_summary(input_wt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:4223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4223)

  Источник: [wavelib.h:297](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L297)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_21eee4040705c64e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wt2_summary](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L297)

- [`math\transform\wt_free`](../../docs/core_catalog/bindings/math.lm2#L41978)

  **Форма вызова [`wt_free`](../../docs/core_catalog/bindings/math.lm2#L41978):**

  ```lm2
  math\transform\wavelib\wt_free(input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:4268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4268)

  Источник: [wavelib.h:301](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L301)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_b2b384b494bafc16).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wt_free](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L301)

- [`math\transform\wt_init`](../../docs/core_catalog/bindings/math.lm2#L41529)

  **Форма вызова [`wt_init`](../../docs/core_catalog/bindings/math.lm2#L41529):**

  ```lm2
  math\transform\wavelib\wt_init(input_wave input_method input_siglength input_J)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-40)

  Источник: [wavelib.h:86](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_5376050f6d67c1a1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wt_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L86)

- [`math\transform\wt_summary`](../../docs/core_catalog/bindings/math.lm2#L41986)

  **Форма вызова [`wt_summary`](../../docs/core_catalog/bindings/math.lm2#L41986):**

  ```lm2
  math\transform\wavelib\wt_summary(input_wt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:4093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4093)

  Источник: [wavelib.h:289](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L289)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_32fcd698d8ec8ca5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wt_summary](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L289)

- [`math\transform\wtree`](../../docs/core_catalog/bindings/math.lm2#L41852)

  **Форма вызова [`wtree`](../../docs/core_catalog/bindings/math.lm2#L41852):**

  ```lm2
  math\transform\wavelib\wtree(input_wt input_inp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1008)

  Источник: [wavelib.h:221](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L221)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_1728cff4783058d9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wtree](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L221)

- [`math\transform\wtree_free`](../../docs/core_catalog/bindings/math.lm2#L42005)

  **Форма вызова [`wtree_free`](../../docs/core_catalog/bindings/math.lm2#L42005):**

  ```lm2
  math\transform\wavelib\wtree_free(input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:4272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4272)

  Источник: [wavelib.h:303](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L303)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_4c69c8588e95ea15).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wtree_free](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L303)

- [`math\transform\wtree_init`](../../docs/core_catalog/bindings/math.lm2#L41574)

  **Форма вызова [`wtree_init`](../../docs/core_catalog/bindings/math.lm2#L41574):**

  ```lm2
  math\transform\wavelib\wtree_init(input_wave input_siglength input_J)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-136)

  Источник: [wavelib.h:112](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L112)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_3cdd0875904a0ed8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wtree_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L112)

- [`math\transform\wtree_summary`](../../docs/core_catalog/bindings/math.lm2#L42013)

  **Форма вызова [`wtree_summary`](../../docs/core_catalog/bindings/math.lm2#L42013):**

  ```lm2
  math\transform\wavelib\wtree_summary(input_wt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wavelib.c:4126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4126)

  Источник: [wavelib.h:291](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/base_wavelib.ru.md#method-capi_d1a6083cb1671f35).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wtree_summary](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L291)

[Все группы операторов](../operators.ru.md)
