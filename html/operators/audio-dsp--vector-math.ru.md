# Векторные и матричные вычисления

Векторные и матричные вычисления — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Скалярное произведение сводит пару векторов к одному значению; векторная арифметика сохраняет набор элементов; матричное умножение суммирует произведения по общей размерности. Размеры и вещественный или комплексный тип задаются выбранным семейством.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L5157) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="adapter-examples"></a>
## Примеры адаптеров на LMX

- [Умножение матриц через `MatrixNativePrepared\liquidFloatMul`](../../docs/core_catalog/signatures/examples/usage.lm2#L43)

### Общая сигнатура подготовленного матричного вызова

Аргумент `request` содержит подготовленные нативные аргументы матричного умножения. Сигнатура `Prepared` описывает вызов, а указатель `@MatrixNativePrepared\liquidFloatMul` выбирает конкретный метод.

```lmx
PreparedSignatureExample:
    @BridgeData\CallRequest: request
    return: @BridgeData\CallResult
    run:
        throws: BridgeLowerError
        @C99MatrixSignatures\Prepared: multiply @MatrixNativePrepared\liquidFloatMul
        return: multiply(request := request)
```

<a id="purpose-vector-math"></a>
## Векторные и матричные вычисления


<a id="family-dsp-dotprod"></a>
### Скалярные произведения

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_v`, `_x`, `_n` | Два входных вектора длины `_n`; объект `dotprod` хранит коэффициенты `_v` и применяет их к `_x`. |
| `_y` | Место для одного скалярного или комплексного результата произведения. |
| `_select` | Выбор реализации вычисления скалярного произведения. |

- [`audio\dsp\dotprod_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46344) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\dotprod_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L46345) — Создать объект скалярного произведения векторов.
- [`audio\dsp\dotprod_cccf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L46346) — Создать объект скалярного произведения с обратным порядком коэффициентов.
- [`audio\dsp\dotprod_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46347) — Удалить объект скалярного произведения и освободить всю внутреннюю память.
- [`audio\dsp\dotprod_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46348) — Вычислить скалярное произведение для входного массива.
- [`audio\dsp\dotprod_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L46349) — Вывести внутренние данные объекта скалярного произведения в стандартный вывод.
- [`audio\dsp\dotprod_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L46350)
- [`audio\dsp\dotprod_cccf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L46351)
- [`audio\dsp\dotprod_cccf_run`](../../docs/core_catalog/bindings/audio.lm2#L46352) — Вычислить скалярное произведение без создания объекта.
- [`audio\dsp\dotprod_cccf_run4`](../../docs/core_catalog/bindings/audio.lm2#L46353)
- [`audio\dsp\dotprod_cccf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L46354) — Выбрать способ выполнения во время работы.
- [`audio\dsp\dotprod_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46355) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\dotprod_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L46356) — Создать объект скалярного произведения векторов.
- [`audio\dsp\dotprod_crcf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L46357) — Создать объект скалярного произведения с обратным порядком коэффициентов.
- [`audio\dsp\dotprod_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46358) — Удалить объект скалярного произведения и освободить всю внутреннюю память.
- [`audio\dsp\dotprod_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46359) — Вычислить скалярное произведение для входного массива.
- [`audio\dsp\dotprod_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L46360) — Вывести внутренние данные объекта скалярного произведения в стандартный вывод.
- [`audio\dsp\dotprod_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L46361)
- [`audio\dsp\dotprod_crcf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L46362)
- [`audio\dsp\dotprod_crcf_run`](../../docs/core_catalog/bindings/audio.lm2#L46363) — Вычислить скалярное произведение без создания объекта.
- [`audio\dsp\dotprod_crcf_run4`](../../docs/core_catalog/bindings/audio.lm2#L46364)
- [`audio\dsp\dotprod_crcf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L46365) — Выбрать способ выполнения во время работы.
- [`audio\dsp\dotprod_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46366) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\dotprod_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L46367) — Создать объект скалярного произведения векторов.
- [`audio\dsp\dotprod_rrrf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L46368) — Создать объект скалярного произведения с обратным порядком коэффициентов.
- [`audio\dsp\dotprod_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46369) — Удалить объект скалярного произведения и освободить всю внутреннюю память.
- [`audio\dsp\dotprod_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46370) — Вычислить скалярное произведение для входного массива.
- [`audio\dsp\dotprod_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L46371) — Вывести внутренние данные объекта скалярного произведения в стандартный вывод.
- [`audio\dsp\dotprod_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L46372)
- [`audio\dsp\dotprod_rrrf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L46373)
- [`audio\dsp\dotprod_rrrf_run`](../../docs/core_catalog/bindings/audio.lm2#L46374) — Вычислить скалярное произведение без создания объекта.
- [`audio\dsp\dotprod_rrrf_run4`](../../docs/core_catalog/bindings/audio.lm2#L46375)
- [`audio\dsp\dotprod_rrrf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L46376) — Выбрать способ выполнения во время работы.
- [`audio\dsp\liquid_bdotprod`](../../docs/core_catalog/bindings/audio.lm2#L47215) — Вычислить двоичное скалярное произведение двух целых чисел.
- [`audio\dsp\liquid_bdotprod_uint16`](../../docs/core_catalog/bindings/audio.lm2#L47216) — Вычислить двоичные скалярные произведения 16-битных слов.
- [`audio\dsp\liquid_bdotprod_uint32`](../../docs/core_catalog/bindings/audio.lm2#L47217) — Вычислить двоичные скалярные произведения 32-битных слов.
- [`audio\dsp\liquid_bdotprod_uint8`](../../docs/core_catalog/bindings/audio.lm2#L47218) — Вычислить двоичные скалярные произведения 8-битных слов.
- [`audio\dsp\liquid_sumsqcf`](../../docs/core_catalog/bindings/audio.lm2#L47359)
- [`audio\dsp\liquid_sumsqf`](../../docs/core_catalog/bindings/audio.lm2#L47360)


<a id="family-dsp-vector"></a>
### Векторные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `_x`, `_y`, `_n` | Входной вектор и второй вектор/выход выбранной операции; `_n` задаёт число компонентов. |
| `_z` | Выходной вектор для бинарных операций, имеющих отдельное назначение. |
| `_c`, `_a`, `_b` | Скалярный множитель, добавка или ограничивающие значения. |
| `_theta` | Угол поворота комплексных отсчётов в радианах. |

- [`audio\dsp\liquid_compare_float`](../../docs/core_catalog/bindings/audio.lm2#L47226) — Сравнить два значения `float`, например для `qsort`.
- [`audio\dsp\liquid_vectorcf_abs`](../../docs/core_catalog/bindings/audio.lm2#L47376) — Вычислить модуль каждого элемента: `y[i] = \|x[i]\|`.
- [`audio\dsp\liquid_vectorcf_add`](../../docs/core_catalog/bindings/audio.lm2#L47377) — Сложить элементы попарно: `z[i] = x[i] + y[i]`.
- [`audio\dsp\liquid_vectorcf_addscalar`](../../docs/core_catalog/bindings/audio.lm2#L47378) — Прибавить скаляр к каждому элементу: `y[i] = x[i] + c`.
- [`audio\dsp\liquid_vectorcf_carg`](../../docs/core_catalog/bindings/audio.lm2#L47379) — Вычислить фазу каждого элемента: `theta[i] = arg(x[i])`.
- [`audio\dsp\liquid_vectorcf_cexpj`](../../docs/core_catalog/bindings/audio.lm2#L47380) — Вычислить комплексное вращение фазы: `x[i] = exp(j theta[i])`.
- [`audio\dsp\liquid_vectorcf_init`](../../docs/core_catalog/bindings/audio.lm2#L47381) — Заполнить вектор скаляром: `x[i] = c`.
- [`audio\dsp\liquid_vectorcf_mul`](../../docs/core_catalog/bindings/audio.lm2#L47382) — Перемножить элементы попарно: `z[i] = x[i] * y[i]`.
- [`audio\dsp\liquid_vectorcf_mulscalar`](../../docs/core_catalog/bindings/audio.lm2#L47383) — Умножить каждый элемент на скаляр: `y[i] = x[i] * c`.
- [`audio\dsp\liquid_vectorcf_norm`](../../docs/core_catalog/bindings/audio.lm2#L47384) — Вычислить норму l₂: `sqrt(sum(\|x\|²))`.
- [`audio\dsp\liquid_vectorcf_normalize`](../../docs/core_catalog/bindings/audio.lm2#L47385) — Нормировать вектор по норме l₂: `y[i] = x[i]/norm(x)`.
- [`audio\dsp\liquid_vectorcf_pnorm`](../../docs/core_catalog/bindings/audio.lm2#L47386) — Вычислить норму lₚ: `sum(\|x\|ᵖ)^(1/p)`.
- [`audio\dsp\liquid_vectorcf_sumsq`](../../docs/core_catalog/bindings/audio.lm2#L47387) — Вычислить сумму квадратов модулей: `sum(\|x\|²)`.
- [`audio\dsp\liquid_vectorf_abs`](../../docs/core_catalog/bindings/audio.lm2#L47388) — Вычислить модуль каждого элемента: `y[i] = \|x[i]\|`.
- [`audio\dsp\liquid_vectorf_add`](../../docs/core_catalog/bindings/audio.lm2#L47389) — Сложить элементы попарно: `z[i] = x[i] + y[i]`.
- [`audio\dsp\liquid_vectorf_addscalar`](../../docs/core_catalog/bindings/audio.lm2#L47390) — Прибавить скаляр к каждому элементу: `y[i] = x[i] + c`.
- [`audio\dsp\liquid_vectorf_carg`](../../docs/core_catalog/bindings/audio.lm2#L47391) — Вычислить фазу каждого элемента: `theta[i] = arg(x[i])`.
- [`audio\dsp\liquid_vectorf_cexpj`](../../docs/core_catalog/bindings/audio.lm2#L47392) — Вычислить комплексное вращение фазы: `x[i] = exp(j theta[i])`.
- [`audio\dsp\liquid_vectorf_init`](../../docs/core_catalog/bindings/audio.lm2#L47393) — Заполнить вектор скаляром: `x[i] = c`.
- [`audio\dsp\liquid_vectorf_mul`](../../docs/core_catalog/bindings/audio.lm2#L47394) — Перемножить элементы попарно: `z[i] = x[i] * y[i]`.
- [`audio\dsp\liquid_vectorf_mulscalar`](../../docs/core_catalog/bindings/audio.lm2#L47395) — Умножить каждый элемент на скаляр: `y[i] = x[i] * c`.
- [`audio\dsp\liquid_vectorf_norm`](../../docs/core_catalog/bindings/audio.lm2#L47396) — Вычислить норму l₂: `sqrt(sum(\|x\|²))`.
- [`audio\dsp\liquid_vectorf_normalize`](../../docs/core_catalog/bindings/audio.lm2#L47397) — Нормировать вектор по норме l₂: `y[i] = x[i]/norm(x)`.
- [`audio\dsp\liquid_vectorf_pnorm`](../../docs/core_catalog/bindings/audio.lm2#L47398) — Вычислить норму lₚ: `sum(\|x\|ᵖ)^(1/p)`.
- [`audio\dsp\liquid_vectorf_sumsq`](../../docs/core_catalog/bindings/audio.lm2#L47399) — Вычислить сумму квадратов модулей: `sum(\|x\|²)`.


<a id="family-audio-log"></a>
### Диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_level`, `_file`, `_line`, `_format`, `_ap` | Уровень, исходная позиция, формат и подготовленный список аргументов сообщения. |

- [`audio\dsp\liquid_vlog`](../../docs/core_catalog/bindings/audio.lm2#L47400) — Добавить сообщение с переменным числом аргументов в журнал.


<a id="family-dsp-matrix-real"></a>
### Плотные вещественные матрицы

| Аргументы | Назначение и использование |
| --- | --- |
| `_x`, `_y`, `_z` | Матрицы-операнды и результат `_z`; `trans`, `hermitian` и `inv` преобразуют `_x` на месте. |
| `_r`, `_c`, `_rx`, `_cx`, `_ry`, `_cy`, `_rz`, `_cz` | Размеры «строки × столбцы». Для матричного произведения `_cx = _ry`, результат имеет `_rx × _cy`; `pmul` умножает поэлементно одинаковые формы. |
| `_A`, `_b`, `_n`, `_opts` | Коэффициенты квадратной системы размера `_n`, правая часть и настройки решателя. |
| `_l`, `_u`, `_p` | Выходные нижний/верхний треугольные множители и перестановка для разложения. |

- [`audio\dsp\matrix_add`](../../docs/core_catalog/bindings/audio.lm2#L47402) — Поэлементно сложить матрицы `X` и `Y`, записав результат в `Z`.
- [`audio\dsp\matrix_aug`](../../docs/core_catalog/bindings/audio.lm2#L47403) — Объединить матрицы `X` и `Y`, сохранив результат в `Z`.
- [`audio\dsp\matrix_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L47404) — Решить систему линейных уравнений методом сопряжённых градиентов.
- [`audio\dsp\matrix_chol`](../../docs/core_catalog/bindings/audio.lm2#L47405) — Вычислить разложение Cholesky симметричной или эрмитовой положительно определённой матрицы.
- [`audio\dsp\matrix_det`](../../docs/core_catalog/bindings/audio.lm2#L47406) — Вычислить определитель квадратной матрицы `X`.
- [`audio\dsp\matrix_div`](../../docs/core_catalog/bindings/audio.lm2#L47407) — Решить `X = Y Z` относительно `Z` для квадратных матриц размера `n`.
- [`audio\dsp\matrix_eye`](../../docs/core_catalog/bindings/audio.lm2#L47408) — Создать единичную квадратную матрицу размера `n`.
- [`audio\dsp\matrix_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L47409) — Выполнить исключение Gauss–Jordan для матрицы `X`.
- [`audio\dsp\matrix_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L47410) — Ортонормировать векторы алгоритмом Gram–Schmidt.
- [`audio\dsp\matrix_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L47411) — Выполнить эрмитово сопряжение матрицы `X` на месте.
- [`audio\dsp\matrix_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L47412) — Вычислить `Xᴴ X` для матрицы размера `m × n`.
- [`audio\dsp\matrix_inv`](../../docs/core_catalog/bindings/audio.lm2#L47413) — Вычислить обратную квадратную матрицу `X`.
- [`audio\dsp\matrix_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L47414) — Решить систему `n` линейных уравнений `A x = b`.
- [`audio\dsp\matrix_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L47415) — Выполнить разложение L/U/P методом Crout.
- [`audio\dsp\matrix_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L47416) — Выполнить разложение L/U/P методом Doolittle.
- [`audio\dsp\matrix_mul`](../../docs/core_catalog/bindings/audio.lm2#L47417) — Перемножить матрицы `X` и `Y`, записав результат в `Z`.
- [`audio\dsp\matrix_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L47418) — Вычислить `X Xᴴ` для матрицы размера `m × n`.
- [`audio\dsp\matrix_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L47419) — Вычислить `X Xᵀ` для матрицы размера `m × n`.
- [`audio\dsp\matrix_ones`](../../docs/core_catalog/bindings/audio.lm2#L47420) — Создать матрицу размера `n`, заполненную единицами.
- [`audio\dsp\matrix_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L47421) — Поэлементно разделить матрицы: `Z[i,j] = X[i,j] / Y[i,j]`.
- [`audio\dsp\matrix_pivot`](../../docs/core_catalog/bindings/audio.lm2#L47422) — Выполнить преобразование с опорным элементом `X[i,j]`.
- [`audio\dsp\matrix_pmul`](../../docs/core_catalog/bindings/audio.lm2#L47423) — Поэлементно перемножить матрицы: `Z[i,j] = X[i,j] * Y[i,j]`.
- [`audio\dsp\matrix_print`](../../docs/core_catalog/bindings/audio.lm2#L47424) — Вывести массив как матрицу в `stdout`.
- [`audio\dsp\matrix_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L47425) — Выполнить QR-разложение алгоритмом Gram–Schmidt: `A = Q R`.
- [`audio\dsp\matrix_sub`](../../docs/core_catalog/bindings/audio.lm2#L47426) — Поэлементно вычесть матрицы: `Z[i,j] = X[i,j] - Y[i,j]`.
- [`audio\dsp\matrix_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L47427) — Поменять местами строки `_r1` и `_r2` матрицы `X`.
- [`audio\dsp\matrix_trans`](../../docs/core_catalog/bindings/audio.lm2#L47428) — Транспонировать матрицу `X` на месте.
- [`audio\dsp\matrix_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L47429) — Вычислить `Xᵀ X` для матрицы размера `m × n`.
- [`audio\dsp\matrix_zeros`](../../docs/core_catalog/bindings/audio.lm2#L47430) — Создать нулевую матрицу размера `n`.
- [`audio\dsp\matrixc_add`](../../docs/core_catalog/bindings/audio.lm2#L47431) — Поэлементно сложить матрицы `X` и `Y`, записав результат в `Z`.
- [`audio\dsp\matrixc_aug`](../../docs/core_catalog/bindings/audio.lm2#L47432) — Объединить матрицы `X` и `Y`, сохранив результат в `Z`.
- [`audio\dsp\matrixc_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L47433) — Решить систему линейных уравнений методом сопряжённых градиентов.
- [`audio\dsp\matrixc_chol`](../../docs/core_catalog/bindings/audio.lm2#L47434) — Вычислить разложение Cholesky симметричной или эрмитовой положительно определённой матрицы.
- [`audio\dsp\matrixc_det`](../../docs/core_catalog/bindings/audio.lm2#L47435) — Вычислить определитель квадратной матрицы `X`.
- [`audio\dsp\matrixc_div`](../../docs/core_catalog/bindings/audio.lm2#L47436) — Решить `X = Y Z` относительно `Z` для квадратных матриц размера `n`.
- [`audio\dsp\matrixc_eye`](../../docs/core_catalog/bindings/audio.lm2#L47437) — Создать единичную квадратную матрицу размера `n`.
- [`audio\dsp\matrixc_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L47438) — Выполнить исключение Gauss–Jordan для матрицы `X`.
- [`audio\dsp\matrixc_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L47439) — Ортонормировать векторы алгоритмом Gram–Schmidt.
- [`audio\dsp\matrixc_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L47440) — Выполнить эрмитово сопряжение матрицы `X` на месте.
- [`audio\dsp\matrixc_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L47441) — Вычислить `Xᴴ X` для матрицы размера `m × n`.
- [`audio\dsp\matrixc_inv`](../../docs/core_catalog/bindings/audio.lm2#L47442) — Вычислить обратную квадратную матрицу `X`.
- [`audio\dsp\matrixc_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L47443) — Решить систему `n` линейных уравнений `A x = b`.
- [`audio\dsp\matrixc_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L47444) — Выполнить разложение L/U/P методом Crout.
- [`audio\dsp\matrixc_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L47445) — Выполнить разложение L/U/P методом Doolittle.
- [`audio\dsp\matrixc_mul`](../../docs/core_catalog/bindings/audio.lm2#L47446) — Перемножить матрицы `X` и `Y`, записав результат в `Z`.
- [`audio\dsp\matrixc_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L47447) — Вычислить `X Xᴴ` для матрицы размера `m × n`.
- [`audio\dsp\matrixc_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L47448) — Вычислить `X Xᵀ` для матрицы размера `m × n`.
- [`audio\dsp\matrixc_ones`](../../docs/core_catalog/bindings/audio.lm2#L47449) — Создать матрицу размера `n`, заполненную единицами.
- [`audio\dsp\matrixc_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L47450) — Поэлементно разделить матрицы: `Z[i,j] = X[i,j] / Y[i,j]`.
- [`audio\dsp\matrixc_pivot`](../../docs/core_catalog/bindings/audio.lm2#L47451) — Выполнить преобразование с опорным элементом `X[i,j]`.
- [`audio\dsp\matrixc_pmul`](../../docs/core_catalog/bindings/audio.lm2#L47452) — Поэлементно перемножить матрицы: `Z[i,j] = X[i,j] * Y[i,j]`.
- [`audio\dsp\matrixc_print`](../../docs/core_catalog/bindings/audio.lm2#L47453) — Вывести массив как матрицу в `stdout`.
- [`audio\dsp\matrixc_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L47454) — Выполнить QR-разложение алгоритмом Gram–Schmidt: `A = Q R`.
- [`audio\dsp\matrixc_sub`](../../docs/core_catalog/bindings/audio.lm2#L47455) — Поэлементно вычесть матрицы: `Z[i,j] = X[i,j] - Y[i,j]`.
- [`audio\dsp\matrixc_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L47456) — Поменять местами строки `_r1` и `_r2` матрицы `X`.
- [`audio\dsp\matrixc_trans`](../../docs/core_catalog/bindings/audio.lm2#L47457) — Транспонировать матрицу `X` на месте.
- [`audio\dsp\matrixc_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L47458) — Вычислить `Xᵀ X` для матрицы размера `m × n`.
- [`audio\dsp\matrixc_zeros`](../../docs/core_catalog/bindings/audio.lm2#L47459) — Создать нулевую матрицу размера `n`.
- [`audio\dsp\matrixf_add`](../../docs/core_catalog/bindings/audio.lm2#L47489) — Поэлементно сложить матрицы `X` и `Y`, записав результат в `Z`.
- [`audio\dsp\matrixf_aug`](../../docs/core_catalog/bindings/audio.lm2#L47490) — Объединить матрицы `X` и `Y`, сохранив результат в `Z`.
- [`audio\dsp\matrixf_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L47491) — Решить систему линейных уравнений методом сопряжённых градиентов.
- [`audio\dsp\matrixf_chol`](../../docs/core_catalog/bindings/audio.lm2#L47492) — Вычислить разложение Cholesky симметричной или эрмитовой положительно определённой матрицы.
- [`audio\dsp\matrixf_det`](../../docs/core_catalog/bindings/audio.lm2#L47493) — Вычислить определитель квадратной матрицы `X`.
- [`audio\dsp\matrixf_div`](../../docs/core_catalog/bindings/audio.lm2#L47494) — Решить `X = Y Z` относительно `Z` для квадратных матриц размера `n`.
- [`audio\dsp\matrixf_eye`](../../docs/core_catalog/bindings/audio.lm2#L47495) — Создать единичную квадратную матрицу размера `n`.
- [`audio\dsp\matrixf_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L47496) — Выполнить исключение Gauss–Jordan для матрицы `X`.
- [`audio\dsp\matrixf_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L47497) — Ортонормировать векторы алгоритмом Gram–Schmidt.
- [`audio\dsp\matrixf_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L47498) — Выполнить эрмитово сопряжение матрицы `X` на месте.
- [`audio\dsp\matrixf_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L47499) — Вычислить `Xᴴ X` для матрицы размера `m × n`.
- [`audio\dsp\matrixf_inv`](../../docs/core_catalog/bindings/audio.lm2#L47500) — Вычислить обратную квадратную матрицу `X`.
- [`audio\dsp\matrixf_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L47501) — Решить систему `n` линейных уравнений `A x = b`.
- [`audio\dsp\matrixf_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L47502) — Выполнить разложение L/U/P методом Crout.
- [`audio\dsp\matrixf_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L47503) — Выполнить разложение L/U/P методом Doolittle.
- [`audio\dsp\matrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L47504) — Перемножить матрицы `X` и `Y`, записав результат в `Z`.
- [`audio\dsp\matrixf_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L47505) — Вычислить `X Xᴴ` для матрицы размера `m × n`.
- [`audio\dsp\matrixf_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L47506) — Вычислить `X Xᵀ` для матрицы размера `m × n`.
- [`audio\dsp\matrixf_ones`](../../docs/core_catalog/bindings/audio.lm2#L47507) — Создать матрицу размера `n`, заполненную единицами.
- [`audio\dsp\matrixf_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L47508) — Поэлементно разделить матрицы: `Z[i,j] = X[i,j] / Y[i,j]`.
- [`audio\dsp\matrixf_pivot`](../../docs/core_catalog/bindings/audio.lm2#L47509) — Выполнить преобразование с опорным элементом `X[i,j]`.
- [`audio\dsp\matrixf_pmul`](../../docs/core_catalog/bindings/audio.lm2#L47510) — Поэлементно перемножить матрицы: `Z[i,j] = X[i,j] * Y[i,j]`.
- [`audio\dsp\matrixf_print`](../../docs/core_catalog/bindings/audio.lm2#L47511) — Вывести массив как матрицу в `stdout`.
- [`audio\dsp\matrixf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L47512) — Выполнить QR-разложение алгоритмом Gram–Schmidt: `A = Q R`.
- [`audio\dsp\matrixf_sub`](../../docs/core_catalog/bindings/audio.lm2#L47513) — Поэлементно вычесть матрицы: `Z[i,j] = X[i,j] - Y[i,j]`.
- [`audio\dsp\matrixf_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L47514) — Поменять местами строки `_r1` и `_r2` матрицы `X`.
- [`audio\dsp\matrixf_trans`](../../docs/core_catalog/bindings/audio.lm2#L47515) — Транспонировать матрицу `X` на месте.
- [`audio\dsp\matrixf_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L47516) — Вычислить `Xᵀ X` для матрицы размера `m × n`.
- [`audio\dsp\matrixf_zeros`](../../docs/core_catalog/bindings/audio.lm2#L47517) — Создать нулевую матрицу размера `n`.


<a id="family-dsp-matrix-complex"></a>
### Плотные комплексные матрицы

| Аргументы | Назначение и использование |
| --- | --- |
| `_x`, `_y`, `_z` | Матрицы-операнды и результат `_z`; `trans`, `hermitian` и `inv` преобразуют `_x` на месте. |
| `_r`, `_c`, `_rx`, `_cx`, `_ry`, `_cy`, `_rz`, `_cz` | Размеры «строки × столбцы». Для матричного произведения `_cx = _ry`, результат имеет `_rx × _cy`; `pmul` умножает поэлементно одинаковые формы. |
| `_A`, `_b`, `_n`, `_opts` | Коэффициенты квадратной системы размера `_n`, правая часть и настройки решателя. |
| `_l`, `_u`, `_p` | Выходные нижний/верхний треугольные множители и перестановка для разложения. |

- [`audio\dsp\matrixcf_add`](../../docs/core_catalog/bindings/audio.lm2#L47460) — Поэлементно сложить матрицы `X` и `Y`, записав результат в `Z`.
- [`audio\dsp\matrixcf_aug`](../../docs/core_catalog/bindings/audio.lm2#L47461) — Объединить матрицы `X` и `Y`, сохранив результат в `Z`.
- [`audio\dsp\matrixcf_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L47462) — Решить систему линейных уравнений методом сопряжённых градиентов.
- [`audio\dsp\matrixcf_chol`](../../docs/core_catalog/bindings/audio.lm2#L47463) — Вычислить разложение Cholesky симметричной или эрмитовой положительно определённой матрицы.
- [`audio\dsp\matrixcf_det`](../../docs/core_catalog/bindings/audio.lm2#L47464) — Вычислить определитель квадратной матрицы `X`.
- [`audio\dsp\matrixcf_div`](../../docs/core_catalog/bindings/audio.lm2#L47465) — Решить `X = Y Z` относительно `Z` для квадратных матриц размера `n`.
- [`audio\dsp\matrixcf_eye`](../../docs/core_catalog/bindings/audio.lm2#L47466) — Создать единичную квадратную матрицу размера `n`.
- [`audio\dsp\matrixcf_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L47467) — Выполнить исключение Gauss–Jordan для матрицы `X`.
- [`audio\dsp\matrixcf_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L47468) — Ортонормировать векторы алгоритмом Gram–Schmidt.
- [`audio\dsp\matrixcf_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L47469) — Выполнить эрмитово сопряжение матрицы `X` на месте.
- [`audio\dsp\matrixcf_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L47470) — Вычислить `Xᴴ X` для матрицы размера `m × n`.
- [`audio\dsp\matrixcf_inv`](../../docs/core_catalog/bindings/audio.lm2#L47471) — Вычислить обратную квадратную матрицу `X`.
- [`audio\dsp\matrixcf_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L47472) — Решить систему `n` линейных уравнений `A x = b`.
- [`audio\dsp\matrixcf_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L47473) — Выполнить разложение L/U/P методом Crout.
- [`audio\dsp\matrixcf_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L47474) — Выполнить разложение L/U/P методом Doolittle.
- [`audio\dsp\matrixcf_mul`](../../docs/core_catalog/bindings/audio.lm2#L47475) — Перемножить матрицы `X` и `Y`, записав результат в `Z`.
- [`audio\dsp\matrixcf_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L47476) — Вычислить `X Xᴴ` для матрицы размера `m × n`.
- [`audio\dsp\matrixcf_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L47477) — Вычислить `X Xᵀ` для матрицы размера `m × n`.
- [`audio\dsp\matrixcf_ones`](../../docs/core_catalog/bindings/audio.lm2#L47478) — Создать матрицу размера `n`, заполненную единицами.
- [`audio\dsp\matrixcf_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L47479) — Поэлементно разделить матрицы: `Z[i,j] = X[i,j] / Y[i,j]`.
- [`audio\dsp\matrixcf_pivot`](../../docs/core_catalog/bindings/audio.lm2#L47480) — Выполнить преобразование с опорным элементом `X[i,j]`.
- [`audio\dsp\matrixcf_pmul`](../../docs/core_catalog/bindings/audio.lm2#L47481) — Поэлементно перемножить матрицы: `Z[i,j] = X[i,j] * Y[i,j]`.
- [`audio\dsp\matrixcf_print`](../../docs/core_catalog/bindings/audio.lm2#L47482) — Вывести массив как матрицу в `stdout`.
- [`audio\dsp\matrixcf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L47483) — Выполнить QR-разложение алгоритмом Gram–Schmidt: `A = Q R`.
- [`audio\dsp\matrixcf_sub`](../../docs/core_catalog/bindings/audio.lm2#L47484) — Поэлементно вычесть матрицы: `Z[i,j] = X[i,j] - Y[i,j]`.
- [`audio\dsp\matrixcf_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L47485) — Поменять местами строки `_r1` и `_r2` матрицы `X`.
- [`audio\dsp\matrixcf_trans`](../../docs/core_catalog/bindings/audio.lm2#L47486) — Транспонировать матрицу `X` на месте.
- [`audio\dsp\matrixcf_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L47487) — Вычислить `Xᵀ X` для матрицы размера `m × n`.
- [`audio\dsp\matrixcf_zeros`](../../docs/core_catalog/bindings/audio.lm2#L47488) — Создать нулевую матрицу размера `n`.


<a id="family-dsp-polynomial"></a>
### Полиномы

| Аргументы | Назначение и использование |
| --- | --- |
| `_p`, `_poly`, `_k` | Коэффициенты по возрастанию степени; `_k` — их число, степень равна `_k−1`. При fit сюда записывается результат. |
| `_x`, `_y`, `_n`, `_x0` | Для fit/interpolation — `_n` точек и их значений; `_x0` — точка вычисления. Для `val` `_x` — одно значение аргумента. |
| `_w`, `_roots` | Барицентрические веса либо выходной массив `_k−1` корней. |
| `_a`, `_b`, `_c`, `_order_a`, `_order_b` | Множимые полиномы с указанными порядками и массив коэффициентов результата. |

- [`audio\dsp\poly_findroots`](../../docs/core_catalog/bindings/audio.lm2#L47760) — Найти комплексные корни полинома.
- [`audio\dsp\poly_findroots_bairstow`](../../docs/core_catalog/bindings/audio.lm2#L47761) — Найти комплексные корни полинома методом Bairstow.
- [`audio\dsp\poly_fit`](../../docs/core_catalog/bindings/audio.lm2#L47763) — Подобрать полином по данным методом наименьших квадратов.
- [`audio\dsp\poly_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L47764) — Построить точный интерполяционный полином Lagrange по набору данных.
- [`audio\dsp\poly_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L47765) — Построить интерполяционный полином Lagrange в барицентрической форме.
- [`audio\dsp\poly_mul`](../../docs/core_catalog/bindings/audio.lm2#L47767) — Перемножить полиномы `a` и `b`; длина массива коэффициентов результата равна `length(a) + length(b) - 1`.
- [`audio\dsp\poly_val`](../../docs/core_catalog/bindings/audio.lm2#L47768) — Вычислить полином `_p` в точке `_x`.
- [`audio\dsp\poly_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L47769) — Выполнить интерполяцию Lagrange с барицентрическими весами.
- [`audio\dsp\polyc_findroots`](../../docs/core_catalog/bindings/audio.lm2#L47774) — Найти комплексные корни полинома.
- [`audio\dsp\polyc_findroots_bairstow`](../../docs/core_catalog/bindings/audio.lm2#L47775) — Найти комплексные корни полинома методом Bairstow.
- [`audio\dsp\polyc_fit`](../../docs/core_catalog/bindings/audio.lm2#L47777) — Подобрать полином по данным методом наименьших квадратов.
- [`audio\dsp\polyc_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L47778) — Построить точный интерполяционный полином Lagrange по набору данных.
- [`audio\dsp\polyc_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L47779) — Построить интерполяционный полином Lagrange в барицентрической форме.
- [`audio\dsp\polyc_mul`](../../docs/core_catalog/bindings/audio.lm2#L47781) — Перемножить полиномы `a` и `b`; длина массива коэффициентов результата равна `length(a) + length(b) - 1`.
- [`audio\dsp\polyc_val`](../../docs/core_catalog/bindings/audio.lm2#L47782) — Вычислить полином `_p` в точке `_x`.
- [`audio\dsp\polyc_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L47783) — Выполнить интерполяцию Lagrange с барицентрическими весами.
- [`audio\dsp\polycf_findroots`](../../docs/core_catalog/bindings/audio.lm2#L47788) — Найти комплексные корни полинома.
- [`audio\dsp\polycf_findroots_bairstow`](../../docs/core_catalog/bindings/audio.lm2#L47789) — Найти комплексные корни полинома методом Bairstow.
- [`audio\dsp\polycf_fit`](../../docs/core_catalog/bindings/audio.lm2#L47791) — Подобрать полином по данным методом наименьших квадратов.
- [`audio\dsp\polycf_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L47792) — Построить точный интерполяционный полином Lagrange по набору данных.
- [`audio\dsp\polycf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L47793) — Построить интерполяционный полином Lagrange в барицентрической форме.
- [`audio\dsp\polycf_mul`](../../docs/core_catalog/bindings/audio.lm2#L47795) — Перемножить полиномы `a` и `b`; длина массива коэффициентов результата равна `length(a) + length(b) - 1`.
- [`audio\dsp\polycf_val`](../../docs/core_catalog/bindings/audio.lm2#L47796) — Вычислить полином `_p` в точке `_x`.
- [`audio\dsp\polycf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L47797) — Выполнить интерполяцию Lagrange с барицентрическими весами.
- [`audio\dsp\polyf_findroots`](../../docs/core_catalog/bindings/audio.lm2#L47802) — Найти комплексные корни полинома.
- [`audio\dsp\polyf_findroots_bairstow`](../../docs/core_catalog/bindings/audio.lm2#L47803) — Найти комплексные корни полинома методом Bairstow.
- [`audio\dsp\polyf_fit`](../../docs/core_catalog/bindings/audio.lm2#L47805) — Подобрать полином по данным методом наименьших квадратов.
- [`audio\dsp\polyf_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L47806) — Построить точный интерполяционный полином Lagrange по набору данных.
- [`audio\dsp\polyf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L47807) — Построить интерполяционный полином Lagrange в барицентрической форме.
- [`audio\dsp\polyf_mul`](../../docs/core_catalog/bindings/audio.lm2#L47809) — Перемножить полиномы `a` и `b`; длина массива коэффициентов результата равна `length(a) + length(b) - 1`.
- [`audio\dsp\polyf_val`](../../docs/core_catalog/bindings/audio.lm2#L47810) — Вычислить полином `_p` в точке `_x`.
- [`audio\dsp\polyf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L47811) — Выполнить интерполяцию Lagrange с барицентрическими весами.


<a id="family-dsp-smatrix"></a>
### Разреженные матрицы

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_m`, `_n`, `_mx`, `_nx`, `_my`, `_ny` | Числа строк и столбцов; в операциях доступа `_m`, `_n` задают индексы строки и столбца. |
| `_v` | Значение записываемого элемента разреженной матрицы. |
| `_x`, `_y`, `_z`, `_A` | Матрицы или векторы выбранной операции: `_z` — результат бинарных матричных операций, `_y` — выход произведения с вектором. |

- [`audio\dsp\smatrixb_clear`](../../docs/core_catalog/bindings/audio.lm2#L48117) — Обнулить элементы, сохранив выделенную память.
- [`audio\dsp\smatrixb_create`](../../docs/core_catalog/bindings/audio.lm2#L48118) — Создать нулевую разреженную матрицу `M × N`.
- [`audio\dsp\smatrixb_create_array`](../../docs/core_catalog/bindings/audio.lm2#L48119) — Создать разреженную матрицу `M × N` из массива.
- [`audio\dsp\smatrixb_delete`](../../docs/core_catalog/bindings/audio.lm2#L48120) — Удалить элемент по индексу и освободить его память.
- [`audio\dsp\smatrixb_destroy`](../../docs/core_catalog/bindings/audio.lm2#L48121) — Удалить объект и освободить всю внутреннюю память.
- [`audio\dsp\smatrixb_eye`](../../docs/core_catalog/bindings/audio.lm2#L48122) — Сделать матрицу единичной: установить диагональные элементы в `1`, остальные — в `0`.
- [`audio\dsp\smatrixb_get`](../../docs/core_catalog/bindings/audio.lm2#L48123) — Получить элемент матрицы по строке и столбцу.
- [`audio\dsp\smatrixb_insert`](../../docs/core_catalog/bindings/audio.lm2#L48124) — Вставить элемент по индексу, выделив память при необходимости.
- [`audio\dsp\smatrixb_isset`](../../docs/core_catalog/bindings/audio.lm2#L48125) — Проверить, задано ли значение и выделена ли для него память.
- [`audio\dsp\smatrixb_mul`](../../docs/core_catalog/bindings/audio.lm2#L48126) — Перемножить разреженные матрицы: `Z = X Y`.
- [`audio\dsp\smatrixb_mulf`](../../docs/core_catalog/bindings/audio.lm2#L48127) — Умножить разреженную двоичную матрицу на матрицу с плавающей точкой.
- [`audio\dsp\smatrixb_print`](../../docs/core_catalog/bindings/audio.lm2#L48128) — Вывести разреженную матрицу в компактном виде в `stdout`.
- [`audio\dsp\smatrixb_reset`](../../docs/core_catalog/bindings/audio.lm2#L48130) — Обнулить элементы и освободить память.
- [`audio\dsp\smatrixb_set`](../../docs/core_catalog/bindings/audio.lm2#L48131) — Записать элемент матрицы по строке и столбцу, выделив память при необходимости.
- [`audio\dsp\smatrixb_size`](../../docs/core_catalog/bindings/audio.lm2#L48132) — Получить число строк и столбцов разреженной матрицы.
- [`audio\dsp\smatrixb_vmul`](../../docs/core_catalog/bindings/audio.lm2#L48133) — Умножить разреженную матрицу на вектор.
- [`audio\dsp\smatrixb_vmulf`](../../docs/core_catalog/bindings/audio.lm2#L48134) — Умножить разреженную двоичную матрицу на вектор с плавающей точкой.
- [`audio\dsp\smatrixf_clear`](../../docs/core_catalog/bindings/audio.lm2#L48135) — Обнулить элементы, сохранив выделенную память.
- [`audio\dsp\smatrixf_create`](../../docs/core_catalog/bindings/audio.lm2#L48136) — Создать нулевую разреженную матрицу `M × N`.
- [`audio\dsp\smatrixf_create_array`](../../docs/core_catalog/bindings/audio.lm2#L48137) — Создать разреженную матрицу `M × N` из массива.
- [`audio\dsp\smatrixf_delete`](../../docs/core_catalog/bindings/audio.lm2#L48138) — Удалить элемент по индексу и освободить его память.
- [`audio\dsp\smatrixf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L48139) — Удалить объект и освободить всю внутреннюю память.
- [`audio\dsp\smatrixf_eye`](../../docs/core_catalog/bindings/audio.lm2#L48140) — Сделать матрицу единичной: установить диагональные элементы в `1`, остальные — в `0`.
- [`audio\dsp\smatrixf_get`](../../docs/core_catalog/bindings/audio.lm2#L48141) — Получить элемент матрицы по строке и столбцу.
- [`audio\dsp\smatrixf_insert`](../../docs/core_catalog/bindings/audio.lm2#L48142) — Вставить элемент по индексу, выделив память при необходимости.
- [`audio\dsp\smatrixf_isset`](../../docs/core_catalog/bindings/audio.lm2#L48143) — Проверить, задано ли значение и выделена ли для него память.
- [`audio\dsp\smatrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L48144) — Перемножить разреженные матрицы: `Z = X Y`.
- [`audio\dsp\smatrixf_print`](../../docs/core_catalog/bindings/audio.lm2#L48145) — Вывести разреженную матрицу в компактном виде в `stdout`.
- [`audio\dsp\smatrixf_reset`](../../docs/core_catalog/bindings/audio.lm2#L48147) — Обнулить элементы и освободить память.
- [`audio\dsp\smatrixf_set`](../../docs/core_catalog/bindings/audio.lm2#L48148) — Записать элемент матрицы по строке и столбцу, выделив память при необходимости.
- [`audio\dsp\smatrixf_size`](../../docs/core_catalog/bindings/audio.lm2#L48149) — Получить число строк и столбцов разреженной матрицы.
- [`audio\dsp\smatrixf_vmul`](../../docs/core_catalog/bindings/audio.lm2#L48150) — Умножить разреженную матрицу на вектор.
- [`audio\dsp\smatrixi_clear`](../../docs/core_catalog/bindings/audio.lm2#L48151) — Обнулить элементы, сохранив выделенную память.
- [`audio\dsp\smatrixi_create`](../../docs/core_catalog/bindings/audio.lm2#L48152) — Создать нулевую разреженную матрицу `M × N`.
- [`audio\dsp\smatrixi_create_array`](../../docs/core_catalog/bindings/audio.lm2#L48153) — Создать разреженную матрицу `M × N` из массива.
- [`audio\dsp\smatrixi_delete`](../../docs/core_catalog/bindings/audio.lm2#L48154) — Удалить элемент по индексу и освободить его память.
- [`audio\dsp\smatrixi_destroy`](../../docs/core_catalog/bindings/audio.lm2#L48155) — Удалить объект и освободить всю внутреннюю память.
- [`audio\dsp\smatrixi_eye`](../../docs/core_catalog/bindings/audio.lm2#L48156) — Сделать матрицу единичной: установить диагональные элементы в `1`, остальные — в `0`.
- [`audio\dsp\smatrixi_get`](../../docs/core_catalog/bindings/audio.lm2#L48157) — Получить элемент матрицы по строке и столбцу.
- [`audio\dsp\smatrixi_insert`](../../docs/core_catalog/bindings/audio.lm2#L48158) — Вставить элемент по индексу, выделив память при необходимости.
- [`audio\dsp\smatrixi_isset`](../../docs/core_catalog/bindings/audio.lm2#L48159) — Проверить, задано ли значение и выделена ли для него память.
- [`audio\dsp\smatrixi_mul`](../../docs/core_catalog/bindings/audio.lm2#L48160) — Перемножить разреженные матрицы: `Z = X Y`.
- [`audio\dsp\smatrixi_print`](../../docs/core_catalog/bindings/audio.lm2#L48161) — Вывести разреженную матрицу в компактном виде в `stdout`.
- [`audio\dsp\smatrixi_reset`](../../docs/core_catalog/bindings/audio.lm2#L48163) — Обнулить элементы и освободить память.
- [`audio\dsp\smatrixi_set`](../../docs/core_catalog/bindings/audio.lm2#L48164) — Записать элемент матрицы по строке и столбцу, выделив память при необходимости.
- [`audio\dsp\smatrixi_size`](../../docs/core_catalog/bindings/audio.lm2#L48165) — Получить число строк и столбцов разреженной матрицы.
- [`audio\dsp\smatrixi_vmul`](../../docs/core_catalog/bindings/audio.lm2#L48166) — Умножить разреженную матрицу на вектор.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
