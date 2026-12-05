# Векторные и матричные вычисления

Векторные и матричные вычисления — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Группа: `audio\dsp`.

Скалярное произведение сводит пару векторов к одному значению; векторная арифметика сохраняет набор элементов; матричное умножение суммирует произведения по общей размерности. Размеры и вещественный или комплексный тип задаются выбранным семейством.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="adapter-examples"></a>
## Примеры адаптеров на LMX

- [Умножение матриц через `MatrixNativePrepared\liquidFloatMul`](../../docs/core_catalog/signatures/examples/usage.lm3#L46)

### Общая сигнатура подготовленного матричного вызова

Аргумент `request` содержит подготовленные нативные аргументы матричного умножения. Сигнатура `Prepared` описывает вызов, а указатель `@MatrixNativePrepared\liquidFloatMul` выбирает конкретный метод.

```lmx
PreparedSignatureExample:
    @BridgeData\CallRequest: request
    required: request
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

- `audio\dsp\dotprod_cccf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\dotprod_cccf_create` — Создать объект скалярного произведения векторов.
- `audio\dsp\dotprod_cccf_create_rev` — Создать объект скалярного произведения с обратным порядком коэффициентов.
- `audio\dsp\dotprod_cccf_destroy` — Удалить объект скалярного произведения и освободить всю внутреннюю память.
- `audio\dsp\dotprod_cccf_execute` — Вычислить скалярное произведение для входного массива.
- `audio\dsp\dotprod_cccf_print` — Вывести внутренние данные объекта скалярного произведения в стандартный вывод.
- `audio\dsp\dotprod_cccf_recreate`
- `audio\dsp\dotprod_cccf_recreate_rev`
- `audio\dsp\dotprod_cccf_run` — Вычислить скалярное произведение без создания объекта.
- `audio\dsp\dotprod_cccf_run4`
- `audio\dsp\dotprod_cccf_runtime_select` — Выбрать способ выполнения во время работы.
- `audio\dsp\dotprod_crcf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\dotprod_crcf_create` — Создать объект скалярного произведения векторов.
- `audio\dsp\dotprod_crcf_create_rev` — Создать объект скалярного произведения с обратным порядком коэффициентов.
- `audio\dsp\dotprod_crcf_destroy` — Удалить объект скалярного произведения и освободить всю внутреннюю память.
- `audio\dsp\dotprod_crcf_execute` — Вычислить скалярное произведение для входного массива.
- `audio\dsp\dotprod_crcf_print` — Вывести внутренние данные объекта скалярного произведения в стандартный вывод.
- `audio\dsp\dotprod_crcf_recreate`
- `audio\dsp\dotprod_crcf_recreate_rev`
- `audio\dsp\dotprod_crcf_run` — Вычислить скалярное произведение без создания объекта.
- `audio\dsp\dotprod_crcf_run4`
- `audio\dsp\dotprod_crcf_runtime_select` — Выбрать способ выполнения во время работы.
- `audio\dsp\dotprod_rrrf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\dotprod_rrrf_create` — Создать объект скалярного произведения векторов.
- `audio\dsp\dotprod_rrrf_create_rev` — Создать объект скалярного произведения с обратным порядком коэффициентов.
- `audio\dsp\dotprod_rrrf_destroy` — Удалить объект скалярного произведения и освободить всю внутреннюю память.
- `audio\dsp\dotprod_rrrf_execute` — Вычислить скалярное произведение для входного массива.
- `audio\dsp\dotprod_rrrf_print` — Вывести внутренние данные объекта скалярного произведения в стандартный вывод.
- `audio\dsp\dotprod_rrrf_recreate`
- `audio\dsp\dotprod_rrrf_recreate_rev`
- `audio\dsp\dotprod_rrrf_run` — Вычислить скалярное произведение без создания объекта.
- `audio\dsp\dotprod_rrrf_run4`
- `audio\dsp\dotprod_rrrf_runtime_select` — Выбрать способ выполнения во время работы.
- `audio\dsp\liquid_bdotprod` — Вычислить двоичное скалярное произведение двух целых чисел.
- `audio\dsp\liquid_bdotprod_uint16` — Вычислить двоичные скалярные произведения 16-битных слов.
- `audio\dsp\liquid_bdotprod_uint32` — Вычислить двоичные скалярные произведения 32-битных слов.
- `audio\dsp\liquid_bdotprod_uint8` — Вычислить двоичные скалярные произведения 8-битных слов.
- `audio\dsp\liquid_sumsqcf`
- `audio\dsp\liquid_sumsqf`


<a id="family-dsp-vector"></a>
### Векторные операции

- `audio\dsp\liquid_compare_float` — Сравнить два значения `float`, например для `qsort`.
- `audio\dsp\liquid_vectorcf_abs` — Вычислить модуль каждого элемента: `y[i] = \|x[i]\|`.
- `audio\dsp\liquid_vectorcf_add` — Сложить элементы попарно: `z[i] = x[i] + y[i]`.
- `audio\dsp\liquid_vectorcf_addscalar` — Прибавить скаляр к каждому элементу: `y[i] = x[i] + c`.
- `audio\dsp\liquid_vectorcf_carg` — Вычислить фазу каждого элемента: `theta[i] = arg(x[i])`.
- `audio\dsp\liquid_vectorcf_cexpj` — Вычислить комплексное вращение фазы: `x[i] = exp(j theta[i])`.
- `audio\dsp\liquid_vectorcf_init` — Заполнить вектор скаляром: `x[i] = c`.
- `audio\dsp\liquid_vectorcf_mul` — Перемножить элементы попарно: `z[i] = x[i] * y[i]`.
- `audio\dsp\liquid_vectorcf_mulscalar` — Умножить каждый элемент на скаляр: `y[i] = x[i] * c`.
- `audio\dsp\liquid_vectorcf_norm` — Вычислить норму l₂: `sqrt(sum(\|x\|²))`.
- `audio\dsp\liquid_vectorcf_normalize` — Нормировать вектор по норме l₂: `y[i] = x[i]/norm(x)`.
- `audio\dsp\liquid_vectorcf_pnorm` — Вычислить норму lₚ: `sum(\|x\|ᵖ)^(1/p)`.
- `audio\dsp\liquid_vectorcf_sumsq` — Вычислить сумму квадратов модулей: `sum(\|x\|²)`.
- `audio\dsp\liquid_vectorf_abs` — Вычислить модуль каждого элемента: `y[i] = \|x[i]\|`.
- `audio\dsp\liquid_vectorf_add` — Сложить элементы попарно: `z[i] = x[i] + y[i]`.
- `audio\dsp\liquid_vectorf_addscalar` — Прибавить скаляр к каждому элементу: `y[i] = x[i] + c`.
- `audio\dsp\liquid_vectorf_carg` — Вычислить фазу каждого элемента: `theta[i] = arg(x[i])`.
- `audio\dsp\liquid_vectorf_cexpj` — Вычислить комплексное вращение фазы: `x[i] = exp(j theta[i])`.
- `audio\dsp\liquid_vectorf_init` — Заполнить вектор скаляром: `x[i] = c`.
- `audio\dsp\liquid_vectorf_mul` — Перемножить элементы попарно: `z[i] = x[i] * y[i]`.
- `audio\dsp\liquid_vectorf_mulscalar` — Умножить каждый элемент на скаляр: `y[i] = x[i] * c`.
- `audio\dsp\liquid_vectorf_norm` — Вычислить норму l₂: `sqrt(sum(\|x\|²))`.
- `audio\dsp\liquid_vectorf_normalize` — Нормировать вектор по норме l₂: `y[i] = x[i]/norm(x)`.
- `audio\dsp\liquid_vectorf_pnorm` — Вычислить норму lₚ: `sum(\|x\|ᵖ)^(1/p)`.
- `audio\dsp\liquid_vectorf_sumsq` — Вычислить сумму квадратов модулей: `sum(\|x\|²)`.


<a id="family-audio-log"></a>
### Диагностика

- `audio\dsp\liquid_vlog` — Добавить сообщение с переменным числом аргументов в журнал.


<a id="family-dsp-matrix-real"></a>
### Плотные вещественные матрицы

- `audio\dsp\matrix_add` — Поэлементно сложить матрицы `X` и `Y`, записав результат в `Z`.
- `audio\dsp\matrix_aug` — Объединить матрицы `X` и `Y`, сохранив результат в `Z`.
- `audio\dsp\matrix_cgsolve` — Решить систему линейных уравнений методом сопряжённых градиентов.
- `audio\dsp\matrix_chol` — Вычислить разложение Cholesky симметричной или эрмитовой положительно определённой матрицы.
- `audio\dsp\matrix_det` — Вычислить определитель квадратной матрицы `X`.
- `audio\dsp\matrix_div` — Решить `X = Y Z` относительно `Z` для квадратных матриц размера `n`.
- `audio\dsp\matrix_eye` — Создать единичную квадратную матрицу размера `n`.
- `audio\dsp\matrix_gjelim` — Выполнить исключение Gauss–Jordan для матрицы `X`.
- `audio\dsp\matrix_gramschmidt` — Ортонормировать векторы алгоритмом Gram–Schmidt.
- `audio\dsp\matrix_hermitian` — Выполнить эрмитово сопряжение матрицы `X` на месте.
- `audio\dsp\matrix_hermitian_mul` — Вычислить `Xᴴ X` для матрицы размера `m × n`.
- `audio\dsp\matrix_inv` — Вычислить обратную квадратную матрицу `X`.
- `audio\dsp\matrix_linsolve` — Решить систему `n` линейных уравнений `A x = b`.
- `audio\dsp\matrix_ludecomp_crout` — Выполнить разложение L/U/P методом Crout.
- `audio\dsp\matrix_ludecomp_doolittle` — Выполнить разложение L/U/P методом Doolittle.
- `audio\dsp\matrix_mul` — Перемножить матрицы `X` и `Y`, записав результат в `Z`.
- `audio\dsp\matrix_mul_hermitian` — Вычислить `X Xᴴ` для матрицы размера `m × n`.
- `audio\dsp\matrix_mul_transpose` — Вычислить `X Xᵀ` для матрицы размера `m × n`.
- `audio\dsp\matrix_ones` — Создать матрицу размера `n`, заполненную единицами.
- `audio\dsp\matrix_pdiv` — Поэлементно разделить матрицы: `Z[i,j] = X[i,j] / Y[i,j]`.
- `audio\dsp\matrix_pivot` — Выполнить преобразование с опорным элементом `X[i,j]`.
- `audio\dsp\matrix_pmul` — Поэлементно перемножить матрицы: `Z[i,j] = X[i,j] * Y[i,j]`.
- `audio\dsp\matrix_print` — Вывести массив как матрицу в `stdout`.
- `audio\dsp\matrix_qrdecomp_gramschmidt` — Выполнить QR-разложение алгоритмом Gram–Schmidt: `A = Q R`.
- `audio\dsp\matrix_sub` — Поэлементно вычесть матрицы: `Z[i,j] = X[i,j] - Y[i,j]`.
- `audio\dsp\matrix_swaprows` — Поменять местами строки `_r1` и `_r2` матрицы `X`.
- `audio\dsp\matrix_trans` — Транспонировать матрицу `X` на месте.
- `audio\dsp\matrix_transpose_mul` — Вычислить `Xᵀ X` для матрицы размера `m × n`.
- `audio\dsp\matrix_zeros` — Создать нулевую матрицу размера `n`.
- `audio\dsp\matrixc_add` — Поэлементно сложить матрицы `X` и `Y`, записав результат в `Z`.
- `audio\dsp\matrixc_aug` — Объединить матрицы `X` и `Y`, сохранив результат в `Z`.
- `audio\dsp\matrixc_cgsolve` — Решить систему линейных уравнений методом сопряжённых градиентов.
- `audio\dsp\matrixc_chol` — Вычислить разложение Cholesky симметричной или эрмитовой положительно определённой матрицы.
- `audio\dsp\matrixc_det` — Вычислить определитель квадратной матрицы `X`.
- `audio\dsp\matrixc_div` — Решить `X = Y Z` относительно `Z` для квадратных матриц размера `n`.
- `audio\dsp\matrixc_eye` — Создать единичную квадратную матрицу размера `n`.
- `audio\dsp\matrixc_gjelim` — Выполнить исключение Gauss–Jordan для матрицы `X`.
- `audio\dsp\matrixc_gramschmidt` — Ортонормировать векторы алгоритмом Gram–Schmidt.
- `audio\dsp\matrixc_hermitian` — Выполнить эрмитово сопряжение матрицы `X` на месте.
- `audio\dsp\matrixc_hermitian_mul` — Вычислить `Xᴴ X` для матрицы размера `m × n`.
- `audio\dsp\matrixc_inv` — Вычислить обратную квадратную матрицу `X`.
- `audio\dsp\matrixc_linsolve` — Решить систему `n` линейных уравнений `A x = b`.
- `audio\dsp\matrixc_ludecomp_crout` — Выполнить разложение L/U/P методом Crout.
- `audio\dsp\matrixc_ludecomp_doolittle` — Выполнить разложение L/U/P методом Doolittle.
- `audio\dsp\matrixc_mul` — Перемножить матрицы `X` и `Y`, записав результат в `Z`.
- `audio\dsp\matrixc_mul_hermitian` — Вычислить `X Xᴴ` для матрицы размера `m × n`.
- `audio\dsp\matrixc_mul_transpose` — Вычислить `X Xᵀ` для матрицы размера `m × n`.
- `audio\dsp\matrixc_ones` — Создать матрицу размера `n`, заполненную единицами.
- `audio\dsp\matrixc_pdiv` — Поэлементно разделить матрицы: `Z[i,j] = X[i,j] / Y[i,j]`.
- `audio\dsp\matrixc_pivot` — Выполнить преобразование с опорным элементом `X[i,j]`.
- `audio\dsp\matrixc_pmul` — Поэлементно перемножить матрицы: `Z[i,j] = X[i,j] * Y[i,j]`.
- `audio\dsp\matrixc_print` — Вывести массив как матрицу в `stdout`.
- `audio\dsp\matrixc_qrdecomp_gramschmidt` — Выполнить QR-разложение алгоритмом Gram–Schmidt: `A = Q R`.
- `audio\dsp\matrixc_sub` — Поэлементно вычесть матрицы: `Z[i,j] = X[i,j] - Y[i,j]`.
- `audio\dsp\matrixc_swaprows` — Поменять местами строки `_r1` и `_r2` матрицы `X`.
- `audio\dsp\matrixc_trans` — Транспонировать матрицу `X` на месте.
- `audio\dsp\matrixc_transpose_mul` — Вычислить `Xᵀ X` для матрицы размера `m × n`.
- `audio\dsp\matrixc_zeros` — Создать нулевую матрицу размера `n`.
- `audio\dsp\matrixf_add` — Поэлементно сложить матрицы `X` и `Y`, записав результат в `Z`.
- `audio\dsp\matrixf_aug` — Объединить матрицы `X` и `Y`, сохранив результат в `Z`.
- `audio\dsp\matrixf_cgsolve` — Решить систему линейных уравнений методом сопряжённых градиентов.
- `audio\dsp\matrixf_chol` — Вычислить разложение Cholesky симметричной или эрмитовой положительно определённой матрицы.
- `audio\dsp\matrixf_det` — Вычислить определитель квадратной матрицы `X`.
- `audio\dsp\matrixf_div` — Решить `X = Y Z` относительно `Z` для квадратных матриц размера `n`.
- `audio\dsp\matrixf_eye` — Создать единичную квадратную матрицу размера `n`.
- `audio\dsp\matrixf_gjelim` — Выполнить исключение Gauss–Jordan для матрицы `X`.
- `audio\dsp\matrixf_gramschmidt` — Ортонормировать векторы алгоритмом Gram–Schmidt.
- `audio\dsp\matrixf_hermitian` — Выполнить эрмитово сопряжение матрицы `X` на месте.
- `audio\dsp\matrixf_hermitian_mul` — Вычислить `Xᴴ X` для матрицы размера `m × n`.
- `audio\dsp\matrixf_inv` — Вычислить обратную квадратную матрицу `X`.
- `audio\dsp\matrixf_linsolve` — Решить систему `n` линейных уравнений `A x = b`.
- `audio\dsp\matrixf_ludecomp_crout` — Выполнить разложение L/U/P методом Crout.
- `audio\dsp\matrixf_ludecomp_doolittle` — Выполнить разложение L/U/P методом Doolittle.
- `audio\dsp\matrixf_mul` — Перемножить матрицы `X` и `Y`, записав результат в `Z`.
- `audio\dsp\matrixf_mul_hermitian` — Вычислить `X Xᴴ` для матрицы размера `m × n`.
- `audio\dsp\matrixf_mul_transpose` — Вычислить `X Xᵀ` для матрицы размера `m × n`.
- `audio\dsp\matrixf_ones` — Создать матрицу размера `n`, заполненную единицами.
- `audio\dsp\matrixf_pdiv` — Поэлементно разделить матрицы: `Z[i,j] = X[i,j] / Y[i,j]`.
- `audio\dsp\matrixf_pivot` — Выполнить преобразование с опорным элементом `X[i,j]`.
- `audio\dsp\matrixf_pmul` — Поэлементно перемножить матрицы: `Z[i,j] = X[i,j] * Y[i,j]`.
- `audio\dsp\matrixf_print` — Вывести массив как матрицу в `stdout`.
- `audio\dsp\matrixf_qrdecomp_gramschmidt` — Выполнить QR-разложение алгоритмом Gram–Schmidt: `A = Q R`.
- `audio\dsp\matrixf_sub` — Поэлементно вычесть матрицы: `Z[i,j] = X[i,j] - Y[i,j]`.
- `audio\dsp\matrixf_swaprows` — Поменять местами строки `_r1` и `_r2` матрицы `X`.
- `audio\dsp\matrixf_trans` — Транспонировать матрицу `X` на месте.
- `audio\dsp\matrixf_transpose_mul` — Вычислить `Xᵀ X` для матрицы размера `m × n`.
- `audio\dsp\matrixf_zeros` — Создать нулевую матрицу размера `n`.


<a id="family-dsp-matrix-complex"></a>
### Плотные комплексные матрицы

- `audio\dsp\matrixcf_add` — Поэлементно сложить матрицы `X` и `Y`, записав результат в `Z`.
- `audio\dsp\matrixcf_aug` — Объединить матрицы `X` и `Y`, сохранив результат в `Z`.
- `audio\dsp\matrixcf_cgsolve` — Решить систему линейных уравнений методом сопряжённых градиентов.
- `audio\dsp\matrixcf_chol` — Вычислить разложение Cholesky симметричной или эрмитовой положительно определённой матрицы.
- `audio\dsp\matrixcf_det` — Вычислить определитель квадратной матрицы `X`.
- `audio\dsp\matrixcf_div` — Решить `X = Y Z` относительно `Z` для квадратных матриц размера `n`.
- `audio\dsp\matrixcf_eye` — Создать единичную квадратную матрицу размера `n`.
- `audio\dsp\matrixcf_gjelim` — Выполнить исключение Gauss–Jordan для матрицы `X`.
- `audio\dsp\matrixcf_gramschmidt` — Ортонормировать векторы алгоритмом Gram–Schmidt.
- `audio\dsp\matrixcf_hermitian` — Выполнить эрмитово сопряжение матрицы `X` на месте.
- `audio\dsp\matrixcf_hermitian_mul` — Вычислить `Xᴴ X` для матрицы размера `m × n`.
- `audio\dsp\matrixcf_inv` — Вычислить обратную квадратную матрицу `X`.
- `audio\dsp\matrixcf_linsolve` — Решить систему `n` линейных уравнений `A x = b`.
- `audio\dsp\matrixcf_ludecomp_crout` — Выполнить разложение L/U/P методом Crout.
- `audio\dsp\matrixcf_ludecomp_doolittle` — Выполнить разложение L/U/P методом Doolittle.
- `audio\dsp\matrixcf_mul` — Перемножить матрицы `X` и `Y`, записав результат в `Z`.
- `audio\dsp\matrixcf_mul_hermitian` — Вычислить `X Xᴴ` для матрицы размера `m × n`.
- `audio\dsp\matrixcf_mul_transpose` — Вычислить `X Xᵀ` для матрицы размера `m × n`.
- `audio\dsp\matrixcf_ones` — Создать матрицу размера `n`, заполненную единицами.
- `audio\dsp\matrixcf_pdiv` — Поэлементно разделить матрицы: `Z[i,j] = X[i,j] / Y[i,j]`.
- `audio\dsp\matrixcf_pivot` — Выполнить преобразование с опорным элементом `X[i,j]`.
- `audio\dsp\matrixcf_pmul` — Поэлементно перемножить матрицы: `Z[i,j] = X[i,j] * Y[i,j]`.
- `audio\dsp\matrixcf_print` — Вывести массив как матрицу в `stdout`.
- `audio\dsp\matrixcf_qrdecomp_gramschmidt` — Выполнить QR-разложение алгоритмом Gram–Schmidt: `A = Q R`.
- `audio\dsp\matrixcf_sub` — Поэлементно вычесть матрицы: `Z[i,j] = X[i,j] - Y[i,j]`.
- `audio\dsp\matrixcf_swaprows` — Поменять местами строки `_r1` и `_r2` матрицы `X`.
- `audio\dsp\matrixcf_trans` — Транспонировать матрицу `X` на месте.
- `audio\dsp\matrixcf_transpose_mul` — Вычислить `Xᵀ X` для матрицы размера `m × n`.
- `audio\dsp\matrixcf_zeros` — Создать нулевую матрицу размера `n`.


<a id="family-dsp-polynomial"></a>
### Полиномы

- `audio\dsp\poly_findroots` — Найти комплексные корни полинома.
- `audio\dsp\poly_findroots_bairstow` — Найти комплексные корни полинома методом Bairstow.
- `audio\dsp\poly_fit` — Подобрать полином по данным методом наименьших квадратов.
- `audio\dsp\poly_fit_lagrange` — Построить точный интерполяционный полином Lagrange по набору данных.
- `audio\dsp\poly_fit_lagrange_barycentric` — Построить интерполяционный полином Lagrange в барицентрической форме.
- `audio\dsp\poly_mul` — Перемножить полиномы `a` и `b`; длина массива коэффициентов результата равна `length(a) + length(b) - 1`.
- `audio\dsp\poly_val` — Вычислить полином `_p` в точке `_x`.
- `audio\dsp\poly_val_lagrange_barycentric` — Выполнить интерполяцию Lagrange с барицентрическими весами.
- `audio\dsp\polyc_findroots` — Найти комплексные корни полинома.
- `audio\dsp\polyc_findroots_bairstow` — Найти комплексные корни полинома методом Bairstow.
- `audio\dsp\polyc_fit` — Подобрать полином по данным методом наименьших квадратов.
- `audio\dsp\polyc_fit_lagrange` — Построить точный интерполяционный полином Lagrange по набору данных.
- `audio\dsp\polyc_fit_lagrange_barycentric` — Построить интерполяционный полином Lagrange в барицентрической форме.
- `audio\dsp\polyc_mul` — Перемножить полиномы `a` и `b`; длина массива коэффициентов результата равна `length(a) + length(b) - 1`.
- `audio\dsp\polyc_val` — Вычислить полином `_p` в точке `_x`.
- `audio\dsp\polyc_val_lagrange_barycentric` — Выполнить интерполяцию Lagrange с барицентрическими весами.
- `audio\dsp\polycf_findroots` — Найти комплексные корни полинома.
- `audio\dsp\polycf_findroots_bairstow` — Найти комплексные корни полинома методом Bairstow.
- `audio\dsp\polycf_fit` — Подобрать полином по данным методом наименьших квадратов.
- `audio\dsp\polycf_fit_lagrange` — Построить точный интерполяционный полином Lagrange по набору данных.
- `audio\dsp\polycf_fit_lagrange_barycentric` — Построить интерполяционный полином Lagrange в барицентрической форме.
- `audio\dsp\polycf_mul` — Перемножить полиномы `a` и `b`; длина массива коэффициентов результата равна `length(a) + length(b) - 1`.
- `audio\dsp\polycf_val` — Вычислить полином `_p` в точке `_x`.
- `audio\dsp\polycf_val_lagrange_barycentric` — Выполнить интерполяцию Lagrange с барицентрическими весами.
- `audio\dsp\polyf_findroots` — Найти комплексные корни полинома.
- `audio\dsp\polyf_findroots_bairstow` — Найти комплексные корни полинома методом Bairstow.
- `audio\dsp\polyf_fit` — Подобрать полином по данным методом наименьших квадратов.
- `audio\dsp\polyf_fit_lagrange` — Построить точный интерполяционный полином Lagrange по набору данных.
- `audio\dsp\polyf_fit_lagrange_barycentric` — Построить интерполяционный полином Lagrange в барицентрической форме.
- `audio\dsp\polyf_mul` — Перемножить полиномы `a` и `b`; длина массива коэффициентов результата равна `length(a) + length(b) - 1`.
- `audio\dsp\polyf_val` — Вычислить полином `_p` в точке `_x`.
- `audio\dsp\polyf_val_lagrange_barycentric` — Выполнить интерполяцию Lagrange с барицентрическими весами.


<a id="family-dsp-smatrix"></a>
### Разреженные матрицы

- `audio\dsp\smatrixb_clear` — Обнулить элементы, сохранив выделенную память.
- `audio\dsp\smatrixb_create` — Создать нулевую разреженную матрицу `M × N`.
- `audio\dsp\smatrixb_create_array` — Создать разреженную матрицу `M × N` из массива.
- `audio\dsp\smatrixb_delete` — Удалить элемент по индексу и освободить его память.
- `audio\dsp\smatrixb_destroy` — Удалить объект и освободить всю внутреннюю память.
- `audio\dsp\smatrixb_eye` — Сделать матрицу единичной: установить диагональные элементы в `1`, остальные — в `0`.
- `audio\dsp\smatrixb_get` — Получить элемент матрицы по строке и столбцу.
- `audio\dsp\smatrixb_insert` — Вставить элемент по индексу, выделив память при необходимости.
- `audio\dsp\smatrixb_isset` — Проверить, задано ли значение и выделена ли для него память.
- `audio\dsp\smatrixb_mul` — Перемножить разреженные матрицы: `Z = X Y`.
- `audio\dsp\smatrixb_mulf` — Умножить разреженную двоичную матрицу на матрицу с плавающей точкой.
- `audio\dsp\smatrixb_print` — Вывести разреженную матрицу в компактном виде в `stdout`.
- `audio\dsp\smatrixb_reset` — Обнулить элементы и освободить память.
- `audio\dsp\smatrixb_set` — Записать элемент матрицы по строке и столбцу, выделив память при необходимости.
- `audio\dsp\smatrixb_size` — Получить число строк и столбцов разреженной матрицы.
- `audio\dsp\smatrixb_vmul` — Умножить разреженную матрицу на вектор.
- `audio\dsp\smatrixb_vmulf` — Умножить разреженную двоичную матрицу на вектор с плавающей точкой.
- `audio\dsp\smatrixf_clear` — Обнулить элементы, сохранив выделенную память.
- `audio\dsp\smatrixf_create` — Создать нулевую разреженную матрицу `M × N`.
- `audio\dsp\smatrixf_create_array` — Создать разреженную матрицу `M × N` из массива.
- `audio\dsp\smatrixf_delete` — Удалить элемент по индексу и освободить его память.
- `audio\dsp\smatrixf_destroy` — Удалить объект и освободить всю внутреннюю память.
- `audio\dsp\smatrixf_eye` — Сделать матрицу единичной: установить диагональные элементы в `1`, остальные — в `0`.
- `audio\dsp\smatrixf_get` — Получить элемент матрицы по строке и столбцу.
- `audio\dsp\smatrixf_insert` — Вставить элемент по индексу, выделив память при необходимости.
- `audio\dsp\smatrixf_isset` — Проверить, задано ли значение и выделена ли для него память.
- `audio\dsp\smatrixf_mul` — Перемножить разреженные матрицы: `Z = X Y`.
- `audio\dsp\smatrixf_print` — Вывести разреженную матрицу в компактном виде в `stdout`.
- `audio\dsp\smatrixf_reset` — Обнулить элементы и освободить память.
- `audio\dsp\smatrixf_set` — Записать элемент матрицы по строке и столбцу, выделив память при необходимости.
- `audio\dsp\smatrixf_size` — Получить число строк и столбцов разреженной матрицы.
- `audio\dsp\smatrixf_vmul` — Умножить разреженную матрицу на вектор.
- `audio\dsp\smatrixi_clear` — Обнулить элементы, сохранив выделенную память.
- `audio\dsp\smatrixi_create` — Создать нулевую разреженную матрицу `M × N`.
- `audio\dsp\smatrixi_create_array` — Создать разреженную матрицу `M × N` из массива.
- `audio\dsp\smatrixi_delete` — Удалить элемент по индексу и освободить его память.
- `audio\dsp\smatrixi_destroy` — Удалить объект и освободить всю внутреннюю память.
- `audio\dsp\smatrixi_eye` — Сделать матрицу единичной: установить диагональные элементы в `1`, остальные — в `0`.
- `audio\dsp\smatrixi_get` — Получить элемент матрицы по строке и столбцу.
- `audio\dsp\smatrixi_insert` — Вставить элемент по индексу, выделив память при необходимости.
- `audio\dsp\smatrixi_isset` — Проверить, задано ли значение и выделена ли для него память.
- `audio\dsp\smatrixi_mul` — Перемножить разреженные матрицы: `Z = X Y`.
- `audio\dsp\smatrixi_print` — Вывести разреженную матрицу в компактном виде в `stdout`.
- `audio\dsp\smatrixi_reset` — Обнулить элементы и освободить память.
- `audio\dsp\smatrixi_set` — Записать элемент матрицы по строке и столбцу, выделив память при необходимости.
- `audio\dsp\smatrixi_size` — Получить число строк и столбцов разреженной матрицы.
- `audio\dsp\smatrixi_vmul` — Умножить разреженную матрицу на вектор.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
