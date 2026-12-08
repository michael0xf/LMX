# base:kissfft — справка по методам

Закреплённая версия исходников: `131.1.0`. Лицензия: BSD-3-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_99508543c44899a0"></a>
## `kfc_cleanup`

### Аргументы

Без аргументов.

```c
void KISS_FFT_API kfc_cleanup ( void )
```

освободить все кэшированные object

**Нативный результат:** `void`.

**Форма вызова [`kfc_cleanup`](../math.lm2#L40539):**

```lm2
math\transform\kissfft\kfc_cleanup()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [kfc.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.c&lang=ru#line-63)

Источник: [kfc.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L47) · [kfc.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L48)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_efbe456a765fdfa1"></a>
## `kfc_fft`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nfft` | `int` | Число отсчётов одномерного преобразования Фурье. † |
| `fin` | `@const_kiss_fft_cpx` | Входной массив комплексных отсчётов преобразования Фурье. † |
| `fout` | `@kiss_fft_cpx` | Массив для записи преобразованных комплексных отсчётов. † |

```c
void KISS_FFT_API kfc_fft ( int nfft , const kiss_fft_cpx * fin , kiss_fft_cpx * fout )
```

передовой комплекс FFT

**Нативный результат:** `void`.

**Форма вызова [`kfc_fft`](../math.lm2#L40421):**

```lm2
math\transform\kissfft\kfc_fft(input_nfft input_fin input_fout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kfc.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.c&lang=ru#line-75)

Источник: [kfc.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L42) · [kfc.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L43)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_4d486dcd91cde067"></a>
## `kfc_ifft`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nfft` | `int` | Число отсчётов одномерного преобразования Фурье. † |
| `fin` | `@const_kiss_fft_cpx` | Входной массив комплексных отсчётов преобразования Фурье. † |
| `fout` | `@kiss_fft_cpx` | Массив для записи преобразованных комплексных отсчётов. † |

```c
void KISS_FFT_API kfc_ifft ( int nfft , const kiss_fft_cpx * fin , kiss_fft_cpx * fout )
```

обратный комплекс FFT

**Нативный результат:** `void`.

**Форма вызова [`kfc_ifft`](../math.lm2#L40429):**

```lm2
math\transform\kissfft\kfc_ifft(input_nfft input_fin input_fout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kfc.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.c&lang=ru#line-80)

Источник: [kfc.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L44) · [kfc.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L45)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_fe71bec71a4ba0fb"></a>
## `kiss_fft`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cfg` | `kiss_fft_cfg` | Подготовленная конфигурация FFT с размерами, направлением и заранее вычисленными фазовыми множителями. † |
| `fin` | `@const_kiss_fft_cpx` | Входной массив комплексных отсчётов преобразования Фурье. † |
| `fout` | `@kiss_fft_cpx` | Массив для записи преобразованных комплексных отсчётов. † |

```c
void KISS_FFT_API kiss_fft ( kiss_fft_cfg cfg , const kiss_fft_cpx * fin , kiss_fft_cpx * fout )
```

kiss_fft(cfg,in_out_buf)

Выполните FFT для комплексного input buffer.
для прямого FFT fin должно быть f[0] , f[1] , ... ,f[nfft-1] fout будет F[0] , F[1] , ... ,F[nfft-1] Обратите внимание, что каждый элемент является сложным и доступен как f[k].r и f[k].i

**Нативный результат:** `void`.

**Форма вызова [`kiss_fft`](../math.lm2#L40443):**

```lm2
math\transform\kissfft\kiss_fft(input_cfg input_fin input_fout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kiss_fft.c:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=ru#line-397)

Источник: [kiss_fft.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L119) · [kiss_fft.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L129)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_8318dc5908d4364d"></a>
## `kiss_fft_alloc`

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

kiss_fft_alloc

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

**Нативный результат:** `kiss_fft_cfg`.

**Форма вызова [`kiss_fft_alloc`](../math.lm2#L40392):**

```lm2
math\transform\kissfft\kiss_fft_alloc(input_nfft input_inverse_fft input_mem input_lenmem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kiss_fft.c:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=ru#line-337)

Источник: [kiss_fft.c:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.c#L330) · [kiss_fft.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L94) · [kiss_fft.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L117)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_6b5e51bf4cb6ae9f"></a>
## `kiss_fft_cleanup`

### Аргументы

Без аргументов.

```c
void KISS_FFT_API kiss_fft_cleanup ( void )
```

Очищает часть memory, которая управляется внутри. Вызывать не обязательно, но перед выходом вы можете очистить выходные данные compiler.

**Нативный результат:** `void`.

**Форма вызова [`kiss_fft_cleanup`](../math.lm2#L40546):**

```lm2
math\transform\kissfft\kiss_fft_cleanup()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [kiss_fft.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=ru#line-403)

Источник: [kiss_fft.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L140) · [kiss_fft.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L144)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_4488a19c73e22051"></a>
## `kiss_fft_next_fast_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Минимальная длина преобразования; результат — ближайшая допустимая длина с простыми множителями только 2, 3 и 5. † |

**Тип результата LMX:** `int`.

```c
int KISS_FFT_API kiss_fft_next_fast_size ( int n )
```

Возвращает наименьшее integer k, такое, что k>=n и k имеет только множители "fast" (2,3,5)

**Нативный результат:** `int`.

**Пример LMX:**

```lm2
math\transform\kissfft\kiss_fft_next_fast_size(17)
```

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 18. Пример не запускался (NOT_RUN).

**Форма вызова [`kiss_fft_next_fast_size`](../math.lm2#L40280):**

```lm2
math\transform\kissfft\kiss_fft_next_fast_size(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kiss_fft.c:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=ru#line-408)

Источник: [kiss_fft.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L147) · [kiss_fft.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L150)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_55a4d7c587d73fca"></a>
## `kiss_fft_stride`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cfg` | `kiss_fft_cfg` | Подготовленная конфигурация FFT с размерами, направлением и заранее вычисленными фазовыми множителями. † |
| `fin` | `@const_kiss_fft_cpx` | Входной массив комплексных отсчётов преобразования Фурье. † |
| `fout` | `@kiss_fft_cpx` | Массив для записи преобразованных комплексных отсчётов. † |
| `fin_stride` | `int` | Расстояние между последовательными входными отсчётами в комплексных элементах. † |

```c
void KISS_FFT_API kiss_fft_stride ( kiss_fft_cfg cfg , const kiss_fft_cpx * fin , kiss_fft_cpx * fout , int fin_stride )
```

Более общая версия вышеуказанной function. Он считывает входные данные из каждой N-й выборки.

**Нативный результат:** `void`.

**Форма вызова [`kiss_fft_stride`](../math.lm2#L40459):**

```lm2
math\transform\kissfft\kiss_fft_stride(input_cfg input_fin input_fout input_fin_stride)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kiss_fft.c:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=ru#line-371)

Источник: [kiss_fft.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L131) · [kiss_fft.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L134)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_c4861bb39d1b570d"></a>
## `kiss_fftnd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cfg` | `kiss_fftnd_cfg` | Подготовленная конфигурация FFT с размерами, направлением и заранее вычисленными фазовыми множителями. † |
| `fin` | `@const_kiss_fft_cpx` | Входной массив комплексных отсчётов преобразования Фурье. † |
| `fout` | `@kiss_fft_cpx` | Массив для записи преобразованных комплексных отсчётов. † |

```c
void KISS_FFT_API kiss_fftnd ( kiss_fftnd_cfg cfg , const kiss_fft_cpx * fin , kiss_fft_cpx * fout )
```

Это работает, рассматривая одно измерение за раз.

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

**Нативный результат:** `void`.

**Форма вызова [`kiss_fftnd`](../math.lm2#L40473):**

```lm2
math\transform\kissfft\kiss_fftnd(input_cfg input_fin input_fout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kiss_fftnd.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftnd.c&lang=ru#line-156)

Источник: [kiss_fftnd.c:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftnd.c#L94) · [kiss_fftnd.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftnd.h#L21)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_e00b29335be3d451"></a>
## `kiss_fftnd_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dims` | `const_int_ptr` | Массив размеров преобразования, по одному размеру для каждой из ndims осей. † |
| `ndims` | `int` | Количество элементов `dims`. † |
| `inverse_fft` | `int` | Ненулевое значение выбирает обратное преобразование Фурье, нуль — прямое. † |
| `mem` | `@` | Необязательная память вызывающего кода для конфигурации преобразования, используемая вместе с lenmem. † |
| `lenmem` | `@size_t` | Необязательный входной/выходной размер буфера конфигурации в байтах: вместимость на входе и требуемый/использованный размер на выходе. † |

**Тип результата LMX:** `kiss_fftnd_cfg`.

```c
kiss_fftnd_cfg KISS_FFT_API kiss_fftnd_alloc ( const int * dims , int ndims , int inverse_fft , void * mem , size_t * lenmem )
```

**Нативный результат:** `kiss_fftnd_cfg`.

**Форма вызова [`kiss_fftnd_alloc`](../math.lm2#L40358):**

```lm2
math\transform\kissfft\kiss_fftnd_alloc(input_dims input_ndims input_inverse_fft input_mem input_lenmem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kiss_fftnd.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftnd.c&lang=ru#line-20)

Источник: [kiss_fftnd.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftnd.h#L20)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_4ca8e1bfccf3006f"></a>
## `kiss_fftndr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cfg` | `kiss_fftndr_cfg` | Подготовленная конфигурация FFT с размерами, направлением и заранее вычисленными фазовыми множителями. † |
| `timedata` | `@const_kiss_fft_scalar` | Входные вещественные отсчёты во временной или пространственной области. † |
| `freqdata` | `@kiss_fft_cpx` | Выходной комплексный спектр преобразования вещественных отсчётов. † |

```c
void KISS_FFT_API kiss_fftndr ( kiss_fftndr_cfg cfg , const kiss_fft_scalar * timedata , kiss_fft_cpx * freqdata )
```

dims[0] должны быть четными

Если вы не хотите выделять пространство, используйте mem = lenmem = NULL.

**Нативный результат:** `void`.

**Форма вызова [`kiss_fftndr`](../math.lm2#L40502):**

```lm2
math\transform\kissfft\kiss_fftndr(input_cfg input_timedata input_freqdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kiss_fftndr.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.c&lang=ru#line-74)

Источник: [kiss_fftndr.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftndr.h#L24) · [kiss_fftndr.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftndr.h#L31)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_853c2de1df470a8e"></a>
## `kiss_fftndr_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dims` | `const_int_ptr` | Массив размеров преобразования, по одному размеру для каждой из ndims осей. † |
| `ndims` | `int` | Количество элементов `dims`. † |
| `inverse_fft` | `int` | Ненулевое значение выбирает обратное преобразование Фурье, нуль — прямое. † |
| `mem` | `@` | Необязательная память вызывающего кода для конфигурации преобразования, используемая вместе с lenmem. † |
| `lenmem` | `@size_t` | Необязательный входной/выходной размер буфера конфигурации в байтах: вместимость на входе и требуемый/использованный размер на выходе. † |

**Тип результата LMX:** `kiss_fftndr_cfg`.

```c
kiss_fftndr_cfg KISS_FFT_API kiss_fftndr_alloc ( const int * dims , int ndims , int inverse_fft , void * mem , size_t * lenmem )
```

**Нативный результат:** `kiss_fftndr_cfg`.

**Форма вызова [`kiss_fftndr_alloc`](../math.lm2#L40375):**

```lm2
math\transform\kissfft\kiss_fftndr_alloc(input_dims input_ndims input_inverse_fft input_mem input_lenmem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kiss_fftndr.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.c&lang=ru#line-30)

Источник: [kiss_fftndr.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftndr.h#L23)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_4214401cc8fa50ce"></a>
## `kiss_fftndri`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cfg` | `kiss_fftndr_cfg` | Подготовленная конфигурация FFT с размерами, направлением и заранее вычисленными фазовыми множителями. † |
| `freqdata` | `@const_kiss_fft_cpx` | Входной комплексный спектр для обратного вещественного преобразования. † |
| `timedata` | `@kiss_fft_scalar` | Массив вещественных отсчётов, восстанавливаемых обратным преобразованием. † |

```c
void KISS_FFT_API kiss_fftndri ( kiss_fftndr_cfg cfg , const kiss_fft_cpx * freqdata , kiss_fft_scalar * timedata )
```

входные временные данные имеют dims[0] X dims[1] X ... X dims[ndims-1] скалярные точки выходные данные частоты имеют dims[0] X dims[1] X ... X dims[ndims-1]/2+1 комплексные точки

**Нативный результат:** `void`.

**Форма вызова [`kiss_fftndri`](../math.lm2#L40488):**

```lm2
math\transform\kissfft\kiss_fftndri(input_cfg input_freqdata input_timedata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kiss_fftndr.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.c&lang=ru#line-100)

Источник: [kiss_fftndr.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftndr.h#L35) · [kiss_fftndr.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftndr.h#L40)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_a3e765d3dfc10e81"></a>
## `kiss_fftr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cfg` | `kiss_fftr_cfg` | Подготовленная конфигурация FFT с размерами, направлением и заранее вычисленными фазовыми множителями. † |
| `timedata` | `@const_kiss_fft_scalar` | Входные вещественные отсчёты во временной или пространственной области. † |
| `freqdata` | `@kiss_fft_cpx` | Выходной комплексный спектр преобразования вещественных отсчётов. † |

```c
void KISS_FFT_API kiss_fftr ( kiss_fftr_cfg cfg , const kiss_fft_scalar * timedata , kiss_fft_cpx * freqdata )
```

нффт должно быть четным

Если вы не хотите выделять пространство, используйте mem = lenmem = NULL.

**Нативный результат:** `void`.

**Форма вызова [`kiss_fftr`](../math.lm2#L40530):**

```lm2
math\transform\kissfft\kiss_fftr(input_cfg input_timedata input_freqdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kiss_fftr.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.c&lang=ru#line-63)

Источник: [kiss_fftr.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftr.h#L30) · [kiss_fftr.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftr.h#L37)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)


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

**Форма вызова [`kiss_fftr_alloc`](../math.lm2#L40407):**

```lm2
math\transform\kissfft\kiss_fftr_alloc(input_nfft input_inverse_fft input_mem input_lenmem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kiss_fftr.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.c&lang=ru#line-21)

Источник: [kiss_fftr.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftr.h#L29)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_f184bbf783bbdf1e"></a>
## `kiss_fftri`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cfg` | `kiss_fftr_cfg` | Подготовленная конфигурация FFT с размерами, направлением и заранее вычисленными фазовыми множителями. † |
| `freqdata` | `@const_kiss_fft_cpx` | Входной комплексный спектр для обратного вещественного преобразования. † |
| `timedata` | `@kiss_fft_scalar` | Массив вещественных отсчётов, восстанавливаемых обратным преобразованием. † |

```c
void KISS_FFT_API kiss_fftri ( kiss_fftr_cfg cfg , const kiss_fft_cpx * freqdata , kiss_fft_scalar * timedata )
```

Входные данные времени имеют скалярные точки nfft. Выходные данные частоты имеют комплексные точки nfft/2+1 .

**Нативный результат:** `void`.

**Форма вызова [`kiss_fftri`](../math.lm2#L40516):**

```lm2
math\transform\kissfft\kiss_fftri(input_cfg input_freqdata input_timedata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kiss_fftr.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.c&lang=ru#line-119)

Источник: [kiss_fftr.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftr.h#L38) · [kiss_fftr.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftr.h#L43)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: kissfft](https://github.com/mborgerding/kissfft)
