# Векторные и матричные вычисления

Векторные и матричные вычисления — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Скалярное произведение сводит пару векторов к одному значению; векторная арифметика сохраняет набор элементов; матричное умножение суммирует произведения по общей размерности. Размеры и вещественный или комплексный тип задаются выбранным семейством.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L4636) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="adapter-examples"></a>
## Примеры адаптеров на LMX

- [Умножение матриц через `MatrixNativePrepared\liquidFloatMul`](../../docs/core_catalog/signatures/examples/usage.lm2#L42)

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

- [`audio\dsp\dotprod_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L15959) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\dotprod_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L12714) — Создать объект скалярного произведения векторов.
- [`audio\dsp\dotprod_cccf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L12719) — Создать объект скалярного произведения с обратным порядком коэффициентов.
- [`audio\dsp\dotprod_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15964) — Удалить объект скалярного произведения и освободить всю внутреннюю память.
- [`audio\dsp\dotprod_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9611) — Вычислить скалярное произведение для входного массива.
- [`audio\dsp\dotprod_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L15969) — Вывести внутренние данные объекта скалярного произведения в стандартный вывод.
- [`audio\dsp\dotprod_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L9879)
- [`audio\dsp\dotprod_cccf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L9884)
- [`audio\dsp\dotprod_cccf_run`](../../docs/core_catalog/bindings/audio.lm2#L12589) — Вычислить скалярное произведение без создания объекта.
- [`audio\dsp\dotprod_cccf_run4`](../../docs/core_catalog/bindings/audio.lm2#L12594)
- [`audio\dsp\dotprod_cccf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L19770) — Выбрать способ выполнения во время работы.
- [`audio\dsp\dotprod_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L15974) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\dotprod_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L11338) — Создать объект скалярного произведения векторов.
- [`audio\dsp\dotprod_crcf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L11343) — Создать объект скалярного произведения с обратным порядком коэффициентов.
- [`audio\dsp\dotprod_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15979) — Удалить объект скалярного произведения и освободить всю внутреннюю память.
- [`audio\dsp\dotprod_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9616) — Вычислить скалярное произведение для входного массива.
- [`audio\dsp\dotprod_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L15984) — Вывести внутренние данные объекта скалярного произведения в стандартный вывод.
- [`audio\dsp\dotprod_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L8876)
- [`audio\dsp\dotprod_crcf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L8881)
- [`audio\dsp\dotprod_crcf_run`](../../docs/core_catalog/bindings/audio.lm2#L11257) — Вычислить скалярное произведение без создания объекта.
- [`audio\dsp\dotprod_crcf_run4`](../../docs/core_catalog/bindings/audio.lm2#L11262)
- [`audio\dsp\dotprod_crcf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L19775) — Выбрать способ выполнения во время работы.
- [`audio\dsp\dotprod_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L15989) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\dotprod_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L11348) — Создать объект скалярного произведения векторов.
- [`audio\dsp\dotprod_rrrf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L11353) — Создать объект скалярного произведения с обратным порядком коэффициентов.
- [`audio\dsp\dotprod_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15994) — Удалить объект скалярного произведения и освободить всю внутреннюю память.
- [`audio\dsp\dotprod_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L8593) — Вычислить скалярное произведение для входного массива.
- [`audio\dsp\dotprod_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L15999) — Вывести внутренние данные объекта скалярного произведения в стандартный вывод.
- [`audio\dsp\dotprod_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L8886)
- [`audio\dsp\dotprod_rrrf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L8891)
- [`audio\dsp\dotprod_rrrf_run`](../../docs/core_catalog/bindings/audio.lm2#L11202) — Вычислить скалярное произведение без создания объекта.
- [`audio\dsp\dotprod_rrrf_run4`](../../docs/core_catalog/bindings/audio.lm2#L11207)
- [`audio\dsp\dotprod_rrrf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L19780) — Выбрать способ выполнения во время работы.
- [`audio\dsp\liquid_bdotprod`](../../docs/core_catalog/bindings/audio.lm2#L21009) — Вычислить двоичное скалярное произведение двух целых чисел.
- [`audio\dsp\liquid_bdotprod_uint16`](../../docs/core_catalog/bindings/audio.lm2#L20280) — Вычислить двоичные скалярные произведения 16-битных слов.
- [`audio\dsp\liquid_bdotprod_uint32`](../../docs/core_catalog/bindings/audio.lm2#L20307) — Вычислить двоичные скалярные произведения 32-битных слов.
- [`audio\dsp\liquid_bdotprod_uint8`](../../docs/core_catalog/bindings/audio.lm2#L20319) — Вычислить двоичные скалярные произведения 8-битных слов.
- [`audio\dsp\liquid_sumsqcf`](../../docs/core_catalog/bindings/audio.lm2#L12724)
- [`audio\dsp\liquid_sumsqf`](../../docs/core_catalog/bindings/audio.lm2#L11358)


<a id="family-dsp-vector"></a>
### Векторные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `_x`, `_y`, `_n` | Входной вектор и второй вектор/выход выбранной операции; `_n` задаёт число компонентов. |
| `_z` | Выходной вектор для бинарных операций, имеющих отдельное назначение. |
| `_c`, `_a`, `_b` | Скалярный множитель, добавка или ограничивающие значения. |
| `_theta` | Угол поворота комплексных отсчётов в радианах. |

- [`audio\dsp\liquid_compare_float`](../../docs/core_catalog/bindings/audio.lm2#L20067) — Сравнить два значения `float`, например для `qsort`.
- [`audio\dsp\liquid_vectorcf_abs`](../../docs/core_catalog/bindings/audio.lm2#L12911) — Вычислить модуль каждого элемента: `y[i] = \|x[i]\|`.
- [`audio\dsp\liquid_vectorcf_add`](../../docs/core_catalog/bindings/audio.lm2#L12625) — Сложить элементы попарно: `z[i] = x[i] + y[i]`.
- [`audio\dsp\liquid_vectorcf_addscalar`](../../docs/core_catalog/bindings/audio.lm2#L12863) — Прибавить скаляр к каждому элементу: `y[i] = x[i] + c`.
- [`audio\dsp\liquid_vectorcf_carg`](../../docs/core_catalog/bindings/audio.lm2#L12899) — Вычислить фазу каждого элемента: `theta[i] = arg(x[i])`.
- [`audio\dsp\liquid_vectorcf_cexpj`](../../docs/core_catalog/bindings/audio.lm2#L11844) — Вычислить комплексное вращение фазы: `x[i] = exp(j theta[i])`.
- [`audio\dsp\liquid_vectorcf_init`](../../docs/core_catalog/bindings/audio.lm2#L9759) — Заполнить вектор скаляром: `x[i] = c`.
- [`audio\dsp\liquid_vectorcf_mul`](../../docs/core_catalog/bindings/audio.lm2#L12630) — Перемножить элементы попарно: `z[i] = x[i] * y[i]`.
- [`audio\dsp\liquid_vectorcf_mulscalar`](../../docs/core_catalog/bindings/audio.lm2#L12868) — Умножить каждый элемент на скаляр: `y[i] = x[i] * c`.
- [`audio\dsp\liquid_vectorcf_norm`](../../docs/core_catalog/bindings/audio.lm2#L12740) — Вычислить норму l₂: `sqrt(sum(\|x\|²))`.
- [`audio\dsp\liquid_vectorcf_normalize`](../../docs/core_catalog/bindings/audio.lm2#L13119) — Нормировать вектор по норме l₂: `y[i] = x[i]/norm(x)`.
- [`audio\dsp\liquid_vectorcf_pnorm`](../../docs/core_catalog/bindings/audio.lm2#L12768) — Вычислить норму lₚ: `sum(\|x\|ᵖ)^(1/p)`.
- [`audio\dsp\liquid_vectorcf_sumsq`](../../docs/core_catalog/bindings/audio.lm2#L12745) — Вычислить сумму квадратов модулей: `sum(\|x\|²)`.
- [`audio\dsp\liquid_vectorf_abs`](../../docs/core_catalog/bindings/audio.lm2#L11636) — Вычислить модуль каждого элемента: `y[i] = \|x[i]\|`.
- [`audio\dsp\liquid_vectorf_add`](../../docs/core_catalog/bindings/audio.lm2#L11238) — Сложить элементы попарно: `z[i] = x[i] + y[i]`.
- [`audio\dsp\liquid_vectorf_addscalar`](../../docs/core_catalog/bindings/audio.lm2#L11469) — Прибавить скаляр к каждому элементу: `y[i] = x[i] + c`.
- [`audio\dsp\liquid_vectorf_carg`](../../docs/core_catalog/bindings/audio.lm2#L11607) — Вычислить фазу каждого элемента: `theta[i] = arg(x[i])`.
- [`audio\dsp\liquid_vectorf_cexpj`](../../docs/core_catalog/bindings/audio.lm2#L11595) — Вычислить комплексное вращение фазы: `x[i] = exp(j theta[i])`.
- [`audio\dsp\liquid_vectorf_init`](../../docs/core_catalog/bindings/audio.lm2#L5137) — Заполнить вектор скаляром: `x[i] = c`.
- [`audio\dsp\liquid_vectorf_mul`](../../docs/core_catalog/bindings/audio.lm2#L11243) — Перемножить элементы попарно: `z[i] = x[i] * y[i]`.
- [`audio\dsp\liquid_vectorf_mulscalar`](../../docs/core_catalog/bindings/audio.lm2#L11474) — Умножить каждый элемент на скаляр: `y[i] = x[i] * c`.
- [`audio\dsp\liquid_vectorf_norm`](../../docs/core_catalog/bindings/audio.lm2#L11390) — Вычислить норму l₂: `sqrt(sum(\|x\|²))`.
- [`audio\dsp\liquid_vectorf_normalize`](../../docs/core_catalog/bindings/audio.lm2#L11641) — Нормировать вектор по норме l₂: `y[i] = x[i]/norm(x)`.
- [`audio\dsp\liquid_vectorf_pnorm`](../../docs/core_catalog/bindings/audio.lm2#L11455) — Вычислить норму lₚ: `sum(\|x\|ᵖ)^(1/p)`.
- [`audio\dsp\liquid_vectorf_sumsq`](../../docs/core_catalog/bindings/audio.lm2#L11395) — Вычислить сумму квадратов модулей: `sum(\|x\|²)`.


<a id="family-audio-log"></a>
### Диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_level`, `_file`, `_line`, `_format`, `_ap` | Уровень, исходная позиция, формат и подготовленный список аргументов сообщения. |

- [`audio\dsp\liquid_vlog`](../../docs/core_catalog/bindings/audio.lm2#L7213) — Добавить сообщение с переменным числом аргументов в журнал.


<a id="family-dsp-matrix-real"></a>
### Плотные вещественные матрицы

| Аргументы | Назначение и использование |
| --- | --- |
| `_x`, `_y`, `_z` | Матрицы-операнды и результат `_z`; `trans`, `hermitian` и `inv` преобразуют `_x` на месте. |
| `_r`, `_c`, `_rx`, `_cx`, `_ry`, `_cy`, `_rz`, `_cz` | Размеры «строки × столбцы». Для матричного произведения `_cx = _ry`, результат имеет `_rx × _cy`; `pmul` умножает поэлементно одинаковые формы. |
| `_A`, `_b`, `_n`, `_opts` | Коэффициенты квадратной системы размера `_n`, правая часть и настройки решателя. |
| `_l`, `_u`, `_p` | Выходные нижний/верхний треугольные множители и перестановка для разложения. |

- [`audio\dsp\matrix_add`](../../docs/core_catalog/bindings/audio.lm2#L10960) — Поэлементно сложить матрицы `X` и `Y`, записав результат в `Z`.
- [`audio\dsp\matrix_aug`](../../docs/core_catalog/bindings/audio.lm2#L12175) — Объединить матрицы `X` и `Y`, сохранив результат в `Z`.
- [`audio\dsp\matrix_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L11656) — Решить систему линейных уравнений методом сопряжённых градиентов.
- [`audio\dsp\matrix_chol`](../../docs/core_catalog/bindings/audio.lm2#L11549) — Вычислить разложение Cholesky симметричной или эрмитовой положительно определённой матрицы.
- [`audio\dsp\matrix_det`](../../docs/core_catalog/bindings/audio.lm2#L11967) — Вычислить определитель квадратной матрицы `X`.
- [`audio\dsp\matrix_div`](../../docs/core_catalog/bindings/audio.lm2#L10925) — Решить `X = Y Z` относительно `Z` для квадратных матриц размера `n`.
- [`audio\dsp\matrix_eye`](../../docs/core_catalog/bindings/audio.lm2#L11400) — Создать единичную квадратную матрицу размера `n`.
- [`audio\dsp\matrix_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L11972) — Выполнить исключение Gauss–Jordan для матрицы `X`.
- [`audio\dsp\matrix_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L12204) — Ортонормировать векторы алгоритмом Gram–Schmidt.
- [`audio\dsp\matrix_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L11977) — Выполнить эрмитово сопряжение матрицы `X` на месте.
- [`audio\dsp\matrix_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L12222) — Вычислить `Xᴴ X` для матрицы размера `m × n`.
- [`audio\dsp\matrix_inv`](../../docs/core_catalog/bindings/audio.lm2#L11982) — Вычислить обратную квадратную матрицу `X`.
- [`audio\dsp\matrix_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L11661) — Решить систему `n` линейных уравнений `A x = b`.
- [`audio\dsp\matrix_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L12076) — Выполнить разложение L/U/P методом Crout.
- [`audio\dsp\matrix_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L12081) — Выполнить разложение L/U/P методом Doolittle.
- [`audio\dsp\matrix_mul`](../../docs/core_catalog/bindings/audio.lm2#L12180) — Перемножить матрицы `X` и `Y`, записав результат в `Z`.
- [`audio\dsp\matrix_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L12258) — Вычислить `X Xᴴ` для матрицы размера `m × n`.
- [`audio\dsp\matrix_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L12276) — Вычислить `X Xᵀ` для матрицы размера `m × n`.
- [`audio\dsp\matrix_ones`](../../docs/core_catalog/bindings/audio.lm2#L11987) — Создать матрицу размера `n`, заполненную единицами.
- [`audio\dsp\matrix_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L10965) — Поэлементно разделить матрицы: `Z[i,j] = X[i,j] / Y[i,j]`.
- [`audio\dsp\matrix_pivot`](../../docs/core_catalog/bindings/audio.lm2#L12341) — Выполнить преобразование с опорным элементом `X[i,j]`.
- [`audio\dsp\matrix_pmul`](../../docs/core_catalog/bindings/audio.lm2#L10970) — Поэлементно перемножить матрицы: `Z[i,j] = X[i,j] * Y[i,j]`.
- [`audio\dsp\matrix_print`](../../docs/core_catalog/bindings/audio.lm2#L11992) — Вывести массив как матрицу в `stdout`.
- [`audio\dsp\matrix_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L12123) — Выполнить QR-разложение алгоритмом Gram–Schmidt: `A = Q R`.
- [`audio\dsp\matrix_sub`](../../docs/core_catalog/bindings/audio.lm2#L10975) — Поэлементно вычесть матрицы: `Z[i,j] = X[i,j] - Y[i,j]`.
- [`audio\dsp\matrix_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L12360) — Поменять местами строки `_r1` и `_r2` матрицы `X`.
- [`audio\dsp\matrix_trans`](../../docs/core_catalog/bindings/audio.lm2#L11997) — Транспонировать матрицу `X` на месте.
- [`audio\dsp\matrix_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L12240) — Вычислить `Xᵀ X` для матрицы размера `m × n`.
- [`audio\dsp\matrix_zeros`](../../docs/core_catalog/bindings/audio.lm2#L12002) — Создать нулевую матрицу размера `n`.
- [`audio\dsp\matrixc_add`](../../docs/core_catalog/bindings/audio.lm2#L12522) — Поэлементно сложить матрицы `X` и `Y`, записав результат в `Z`.
- [`audio\dsp\matrixc_aug`](../../docs/core_catalog/bindings/audio.lm2#L13238) — Объединить матрицы `X` и `Y`, сохранив результат в `Z`.
- [`audio\dsp\matrixc_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L12959) — Решить систему линейных уравнений методом сопряжённых градиентов.
- [`audio\dsp\matrixc_chol`](../../docs/core_catalog/bindings/audio.lm2#L13024) — Вычислить разложение Cholesky симметричной или эрмитовой положительно определённой матрицы.
- [`audio\dsp\matrixc_det`](../../docs/core_catalog/bindings/audio.lm2#L13144) — Вычислить определитель квадратной матрицы `X`.
- [`audio\dsp\matrixc_div`](../../docs/core_catalog/bindings/audio.lm2#L12467) — Решить `X = Y Z` относительно `Z` для квадратных матриц размера `n`.
- [`audio\dsp\matrixc_eye`](../../docs/core_catalog/bindings/audio.lm2#L12750) — Создать единичную квадратную матрицу размера `n`.
- [`audio\dsp\matrixc_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L13149) — Выполнить исключение Gauss–Jordan для матрицы `X`.
- [`audio\dsp\matrixc_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L13318) — Ортонормировать векторы алгоритмом Gram–Schmidt.
- [`audio\dsp\matrixc_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L13154) — Выполнить эрмитово сопряжение матрицы `X` на месте.
- [`audio\dsp\matrixc_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L13336) — Вычислить `Xᴴ X` для матрицы размера `m × n`.
- [`audio\dsp\matrixc_inv`](../../docs/core_catalog/bindings/audio.lm2#L13159) — Вычислить обратную квадратную матрицу `X`.
- [`audio\dsp\matrixc_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L12964) — Решить систему `n` линейных уравнений `A x = b`.
- [`audio\dsp\matrixc_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L13269) — Выполнить разложение L/U/P методом Crout.
- [`audio\dsp\matrixc_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L13274) — Выполнить разложение L/U/P методом Doolittle.
- [`audio\dsp\matrixc_mul`](../../docs/core_catalog/bindings/audio.lm2#L13243) — Перемножить матрицы `X` и `Y`, записав результат в `Z`.
- [`audio\dsp\matrixc_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L13372) — Вычислить `X Xᴴ` для матрицы размера `m × n`.
- [`audio\dsp\matrixc_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L13390) — Вычислить `X Xᵀ` для матрицы размера `m × n`.
- [`audio\dsp\matrixc_ones`](../../docs/core_catalog/bindings/audio.lm2#L13164) — Создать матрицу размера `n`, заполненную единицами.
- [`audio\dsp\matrixc_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L12527) — Поэлементно разделить матрицы: `Z[i,j] = X[i,j] / Y[i,j]`.
- [`audio\dsp\matrixc_pivot`](../../docs/core_catalog/bindings/audio.lm2#L13410) — Выполнить преобразование с опорным элементом `X[i,j]`.
- [`audio\dsp\matrixc_pmul`](../../docs/core_catalog/bindings/audio.lm2#L12532) — Поэлементно перемножить матрицы: `Z[i,j] = X[i,j] * Y[i,j]`.
- [`audio\dsp\matrixc_print`](../../docs/core_catalog/bindings/audio.lm2#L13169) — Вывести массив как матрицу в `stdout`.
- [`audio\dsp\matrixc_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L13299) — Выполнить QR-разложение алгоритмом Gram–Schmidt: `A = Q R`.
- [`audio\dsp\matrixc_sub`](../../docs/core_catalog/bindings/audio.lm2#L12537) — Поэлементно вычесть матрицы: `Z[i,j] = X[i,j] - Y[i,j]`.
- [`audio\dsp\matrixc_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L13429) — Поменять местами строки `_r1` и `_r2` матрицы `X`.
- [`audio\dsp\matrixc_trans`](../../docs/core_catalog/bindings/audio.lm2#L13174) — Транспонировать матрицу `X` на месте.
- [`audio\dsp\matrixc_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L13354) — Вычислить `Xᵀ X` для матрицы размера `m × n`.
- [`audio\dsp\matrixc_zeros`](../../docs/core_catalog/bindings/audio.lm2#L13179) — Создать нулевую матрицу размера `n`.
- [`audio\dsp\matrixf_add`](../../docs/core_catalog/bindings/audio.lm2#L10980) — Поэлементно сложить матрицы `X` и `Y`, записав результат в `Z`.
- [`audio\dsp\matrixf_aug`](../../docs/core_catalog/bindings/audio.lm2#L12185) — Объединить матрицы `X` и `Y`, сохранив результат в `Z`.
- [`audio\dsp\matrixf_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L11666) — Решить систему линейных уравнений методом сопряжённых градиентов.
- [`audio\dsp\matrixf_chol`](../../docs/core_catalog/bindings/audio.lm2#L11554) — Вычислить разложение Cholesky симметричной или эрмитовой положительно определённой матрицы.
- [`audio\dsp\matrixf_det`](../../docs/core_catalog/bindings/audio.lm2#L12007) — Вычислить определитель квадратной матрицы `X`.
- [`audio\dsp\matrixf_div`](../../docs/core_catalog/bindings/audio.lm2#L10930) — Решить `X = Y Z` относительно `Z` для квадратных матриц размера `n`.
- [`audio\dsp\matrixf_eye`](../../docs/core_catalog/bindings/audio.lm2#L11405) — Создать единичную квадратную матрицу размера `n`.
- [`audio\dsp\matrixf_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L12012) — Выполнить исключение Gauss–Jordan для матрицы `X`.
- [`audio\dsp\matrixf_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L12209) — Ортонормировать векторы алгоритмом Gram–Schmidt.
- [`audio\dsp\matrixf_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L12017) — Выполнить эрмитово сопряжение матрицы `X` на месте.
- [`audio\dsp\matrixf_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L12227) — Вычислить `Xᴴ X` для матрицы размера `m × n`.
- [`audio\dsp\matrixf_inv`](../../docs/core_catalog/bindings/audio.lm2#L12022) — Вычислить обратную квадратную матрицу `X`.
- [`audio\dsp\matrixf_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L11671) — Решить систему `n` линейных уравнений `A x = b`.
- [`audio\dsp\matrixf_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L12086) — Выполнить разложение L/U/P методом Crout.
- [`audio\dsp\matrixf_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L12091) — Выполнить разложение L/U/P методом Doolittle.
- [`audio\dsp\matrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L12190) — Перемножить матрицы `X` и `Y`, записав результат в `Z`.
- [`audio\dsp\matrixf_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L12263) — Вычислить `X Xᴴ` для матрицы размера `m × n`.
- [`audio\dsp\matrixf_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L12281) — Вычислить `X Xᵀ` для матрицы размера `m × n`.
- [`audio\dsp\matrixf_ones`](../../docs/core_catalog/bindings/audio.lm2#L12027) — Создать матрицу размера `n`, заполненную единицами.
- [`audio\dsp\matrixf_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L10985) — Поэлементно разделить матрицы: `Z[i,j] = X[i,j] / Y[i,j]`.
- [`audio\dsp\matrixf_pivot`](../../docs/core_catalog/bindings/audio.lm2#L12346) — Выполнить преобразование с опорным элементом `X[i,j]`.
- [`audio\dsp\matrixf_pmul`](../../docs/core_catalog/bindings/audio.lm2#L10990) — Поэлементно перемножить матрицы: `Z[i,j] = X[i,j] * Y[i,j]`.
- [`audio\dsp\matrixf_print`](../../docs/core_catalog/bindings/audio.lm2#L12032) — Вывести массив как матрицу в `stdout`.
- [`audio\dsp\matrixf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L12128) — Выполнить QR-разложение алгоритмом Gram–Schmidt: `A = Q R`.
- [`audio\dsp\matrixf_sub`](../../docs/core_catalog/bindings/audio.lm2#L10995) — Поэлементно вычесть матрицы: `Z[i,j] = X[i,j] - Y[i,j]`.
- [`audio\dsp\matrixf_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L12365) — Поменять местами строки `_r1` и `_r2` матрицы `X`.
- [`audio\dsp\matrixf_trans`](../../docs/core_catalog/bindings/audio.lm2#L12037) — Транспонировать матрицу `X` на месте.
- [`audio\dsp\matrixf_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L12245) — Вычислить `Xᵀ X` для матрицы размера `m × n`.
- [`audio\dsp\matrixf_zeros`](../../docs/core_catalog/bindings/audio.lm2#L12042) — Создать нулевую матрицу размера `n`.


<a id="family-dsp-matrix-complex"></a>
### Плотные комплексные матрицы

| Аргументы | Назначение и использование |
| --- | --- |
| `_x`, `_y`, `_z` | Матрицы-операнды и результат `_z`; `trans`, `hermitian` и `inv` преобразуют `_x` на месте. |
| `_r`, `_c`, `_rx`, `_cx`, `_ry`, `_cy`, `_rz`, `_cz` | Размеры «строки × столбцы». Для матричного произведения `_cx = _ry`, результат имеет `_rx × _cy`; `pmul` умножает поэлементно одинаковые формы. |
| `_A`, `_b`, `_n`, `_opts` | Коэффициенты квадратной системы размера `_n`, правая часть и настройки решателя. |
| `_l`, `_u`, `_p` | Выходные нижний/верхний треугольные множители и перестановка для разложения. |

- [`audio\dsp\matrixcf_add`](../../docs/core_catalog/bindings/audio.lm2#L12542) — Поэлементно сложить матрицы `X` и `Y`, записав результат в `Z`.
- [`audio\dsp\matrixcf_aug`](../../docs/core_catalog/bindings/audio.lm2#L13248) — Объединить матрицы `X` и `Y`, сохранив результат в `Z`.
- [`audio\dsp\matrixcf_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L12969) — Решить систему линейных уравнений методом сопряжённых градиентов.
- [`audio\dsp\matrixcf_chol`](../../docs/core_catalog/bindings/audio.lm2#L13029) — Вычислить разложение Cholesky симметричной или эрмитовой положительно определённой матрицы.
- [`audio\dsp\matrixcf_det`](../../docs/core_catalog/bindings/audio.lm2#L13184) — Вычислить определитель квадратной матрицы `X`.
- [`audio\dsp\matrixcf_div`](../../docs/core_catalog/bindings/audio.lm2#L12472) — Решить `X = Y Z` относительно `Z` для квадратных матриц размера `n`.
- [`audio\dsp\matrixcf_eye`](../../docs/core_catalog/bindings/audio.lm2#L12755) — Создать единичную квадратную матрицу размера `n`.
- [`audio\dsp\matrixcf_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L13189) — Выполнить исключение Gauss–Jordan для матрицы `X`.
- [`audio\dsp\matrixcf_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L13323) — Ортонормировать векторы алгоритмом Gram–Schmidt.
- [`audio\dsp\matrixcf_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L13194) — Выполнить эрмитово сопряжение матрицы `X` на месте.
- [`audio\dsp\matrixcf_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L13341) — Вычислить `Xᴴ X` для матрицы размера `m × n`.
- [`audio\dsp\matrixcf_inv`](../../docs/core_catalog/bindings/audio.lm2#L13199) — Вычислить обратную квадратную матрицу `X`.
- [`audio\dsp\matrixcf_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L12974) — Решить систему `n` линейных уравнений `A x = b`.
- [`audio\dsp\matrixcf_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L13279) — Выполнить разложение L/U/P методом Crout.
- [`audio\dsp\matrixcf_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L13284) — Выполнить разложение L/U/P методом Doolittle.
- [`audio\dsp\matrixcf_mul`](../../docs/core_catalog/bindings/audio.lm2#L13253) — Перемножить матрицы `X` и `Y`, записав результат в `Z`.
- [`audio\dsp\matrixcf_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L13377) — Вычислить `X Xᴴ` для матрицы размера `m × n`.
- [`audio\dsp\matrixcf_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L13395) — Вычислить `X Xᵀ` для матрицы размера `m × n`.
- [`audio\dsp\matrixcf_ones`](../../docs/core_catalog/bindings/audio.lm2#L13204) — Создать матрицу размера `n`, заполненную единицами.
- [`audio\dsp\matrixcf_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L12547) — Поэлементно разделить матрицы: `Z[i,j] = X[i,j] / Y[i,j]`.
- [`audio\dsp\matrixcf_pivot`](../../docs/core_catalog/bindings/audio.lm2#L13415) — Выполнить преобразование с опорным элементом `X[i,j]`.
- [`audio\dsp\matrixcf_pmul`](../../docs/core_catalog/bindings/audio.lm2#L12552) — Поэлементно перемножить матрицы: `Z[i,j] = X[i,j] * Y[i,j]`.
- [`audio\dsp\matrixcf_print`](../../docs/core_catalog/bindings/audio.lm2#L13209) — Вывести массив как матрицу в `stdout`.
- [`audio\dsp\matrixcf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L13304) — Выполнить QR-разложение алгоритмом Gram–Schmidt: `A = Q R`.
- [`audio\dsp\matrixcf_sub`](../../docs/core_catalog/bindings/audio.lm2#L12557) — Поэлементно вычесть матрицы: `Z[i,j] = X[i,j] - Y[i,j]`.
- [`audio\dsp\matrixcf_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L13434) — Поменять местами строки `_r1` и `_r2` матрицы `X`.
- [`audio\dsp\matrixcf_trans`](../../docs/core_catalog/bindings/audio.lm2#L13214) — Транспонировать матрицу `X` на месте.
- [`audio\dsp\matrixcf_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L13359) — Вычислить `Xᵀ X` для матрицы размера `m × n`.
- [`audio\dsp\matrixcf_zeros`](../../docs/core_catalog/bindings/audio.lm2#L13219) — Создать нулевую матрицу размера `n`.


<a id="family-dsp-polynomial"></a>
### Полиномы

| Аргументы | Назначение и использование |
| --- | --- |
| `_p`, `_poly`, `_k` | Коэффициенты по возрастанию степени; `_k` — их число, степень равна `_k−1`. При fit сюда записывается результат. |
| `_x`, `_y`, `_n`, `_x0` | Для fit/interpolation — `_n` точек и их значений; `_x0` — точка вычисления. Для `val` `_x` — одно значение аргумента. |
| `_w`, `_roots` | Барицентрические веса либо выходной массив `_k−1` корней. |
| `_a`, `_b`, `_c`, `_order_a`, `_order_b` | Множимые полиномы с указанными порядками и массив коэффициентов результата. |

- [`audio\dsp\poly_findroots`](../../docs/core_catalog/bindings/audio.lm2#L11827) — Найти комплексные корни полинома.
- [`audio\dsp\poly_findroots_bairstow`](../../docs/core_catalog/bindings/audio.lm2#L11800) — Найти комплексные корни полинома методом Bairstow.
- [`audio\dsp\poly_fit`](../../docs/core_catalog/bindings/audio.lm2#L11136) — Подобрать полином по данным методом наименьших квадратов.
- [`audio\dsp\poly_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L11220) — Построить точный интерполяционный полином Lagrange по набору данных.
- [`audio\dsp\poly_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L11619) — Построить интерполяционный полином Lagrange в барицентрической форме.
- [`audio\dsp\poly_mul`](../../docs/core_catalog/bindings/audio.lm2#L11714) — Перемножить полиномы `a` и `b`; длина массива коэффициентов результата равна `length(a) + length(b) - 1`.
- [`audio\dsp\poly_val`](../../docs/core_catalog/bindings/audio.lm2#L11418) — Вычислить полином `_p` в точке `_x`.
- [`audio\dsp\poly_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L10945) — Выполнить интерполяцию Lagrange с барицентрическими весами.
- [`audio\dsp\polyc_findroots`](../../docs/core_catalog/bindings/audio.lm2#L13068) — Найти комплексные корни полинома.
- [`audio\dsp\polyc_findroots_bairstow`](../../docs/core_catalog/bindings/audio.lm2#L13041) — Найти комплексные корни полинома методом Bairstow.
- [`audio\dsp\polyc_fit`](../../docs/core_catalog/bindings/audio.lm2#L12392) — Подобрать полином по данным методом наименьших квадратов.
- [`audio\dsp\polyc_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L12607) — Построить точный интерполяционный полином Lagrange по набору данных.
- [`audio\dsp\polyc_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L13102) — Построить интерполяционный полином Lagrange в барицентрической форме.
- [`audio\dsp\polyc_mul`](../../docs/core_catalog/bindings/audio.lm2#L12989) — Перемножить полиномы `a` и `b`; длина массива коэффициентов результата равна `length(a) + length(b) - 1`.
- [`audio\dsp\polyc_val`](../../docs/core_catalog/bindings/audio.lm2#L12881) — Вычислить полином `_p` в точке `_x`.
- [`audio\dsp\polyc_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L12487) — Выполнить интерполяцию Lagrange с барицентрическими весами.
- [`audio\dsp\polycf_findroots`](../../docs/core_catalog/bindings/audio.lm2#L13073) — Найти комплексные корни полинома.
- [`audio\dsp\polycf_findroots_bairstow`](../../docs/core_catalog/bindings/audio.lm2#L13051) — Найти комплексные корни полинома методом Bairstow.
- [`audio\dsp\polycf_fit`](../../docs/core_catalog/bindings/audio.lm2#L12397) — Подобрать полином по данным методом наименьших квадратов.
- [`audio\dsp\polycf_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L12612) — Построить точный интерполяционный полином Lagrange по набору данных.
- [`audio\dsp\polycf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L13107) — Построить интерполяционный полином Lagrange в барицентрической форме.
- [`audio\dsp\polycf_mul`](../../docs/core_catalog/bindings/audio.lm2#L12994) — Перемножить полиномы `a` и `b`; длина массива коэффициентов результата равна `length(a) + length(b) - 1`.
- [`audio\dsp\polycf_val`](../../docs/core_catalog/bindings/audio.lm2#L12886) — Вычислить полином `_p` в точке `_x`.
- [`audio\dsp\polycf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L12492) — Выполнить интерполяцию Lagrange с барицентрическими весами.
- [`audio\dsp\polyf_findroots`](../../docs/core_catalog/bindings/audio.lm2#L11832) — Найти комплексные корни полинома.
- [`audio\dsp\polyf_findroots_bairstow`](../../docs/core_catalog/bindings/audio.lm2#L11810) — Найти комплексные корни полинома методом Bairstow.
- [`audio\dsp\polyf_fit`](../../docs/core_catalog/bindings/audio.lm2#L11141) — Подобрать полином по данным методом наименьших квадратов.
- [`audio\dsp\polyf_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L11225) — Построить точный интерполяционный полином Lagrange по набору данных.
- [`audio\dsp\polyf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L11624) — Построить интерполяционный полином Lagrange в барицентрической форме.
- [`audio\dsp\polyf_mul`](../../docs/core_catalog/bindings/audio.lm2#L11719) — Перемножить полиномы `a` и `b`; длина массива коэффициентов результата равна `length(a) + length(b) - 1`.
- [`audio\dsp\polyf_val`](../../docs/core_catalog/bindings/audio.lm2#L11443) — Вычислить полином `_p` в точке `_x`.
- [`audio\dsp\polyf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L11010) — Выполнить интерполяцию Lagrange с барицентрическими весами.


<a id="family-dsp-smatrix"></a>
### Разреженные матрицы

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_m`, `_n`, `_mx`, `_nx`, `_my`, `_ny` | Числа строк и столбцов; в операциях доступа `_m`, `_n` задают индексы строки и столбца. |
| `_v` | Значение записываемого элемента разреженной матрицы. |
| `_x`, `_y`, `_z`, `_A` | Матрицы или векторы выбранной операции: `_z` — результат бинарных матричных операций, `_y` — выход произведения с вектором. |

- [`audio\dsp\smatrixb_clear`](../../docs/core_catalog/bindings/audio.lm2#L18824) — Обнулить элементы, сохранив выделенную память.
- [`audio\dsp\smatrixb_create`](../../docs/core_catalog/bindings/audio.lm2#L20635) — Создать нулевую разреженную матрицу `M × N`.
- [`audio\dsp\smatrixb_create_array`](../../docs/core_catalog/bindings/audio.lm2#L11945) — Создать разреженную матрицу `M × N` из массива.
- [`audio\dsp\smatrixb_delete`](../../docs/core_catalog/bindings/audio.lm2#L10685) — Удалить элемент по индексу и освободить его память.
- [`audio\dsp\smatrixb_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18829) — Удалить объект и освободить всю внутреннюю память.
- [`audio\dsp\smatrixb_eye`](../../docs/core_catalog/bindings/audio.lm2#L18834) — Сделать матрицу единичной: установить диагональные элементы в `1`, остальные — в `0`.
- [`audio\dsp\smatrixb_get`](../../docs/core_catalog/bindings/audio.lm2#L10690) — Получить элемент матрицы по строке и столбцу.
- [`audio\dsp\smatrixb_insert`](../../docs/core_catalog/bindings/audio.lm2#L10880) — Вставить элемент по индексу, выделив память при необходимости.
- [`audio\dsp\smatrixb_isset`](../../docs/core_catalog/bindings/audio.lm2#L10695) — Проверить, задано ли значение и выделена ли для него память.
- [`audio\dsp\smatrixb_mul`](../../docs/core_catalog/bindings/audio.lm2#L19970) — Перемножить разреженные матрицы: `Z = X Y`.
- [`audio\dsp\smatrixb_mulf`](../../docs/core_catalog/bindings/audio.lm2#L8777) — Умножить разреженную двоичную матрицу на матрицу с плавающей точкой.
- [`audio\dsp\smatrixb_print`](../../docs/core_catalog/bindings/audio.lm2#L18839) — Вывести разреженную матрицу в компактном виде в `stdout`.
- [`audio\dsp\smatrixb_reset`](../../docs/core_catalog/bindings/audio.lm2#L18849) — Обнулить элементы и освободить память.
- [`audio\dsp\smatrixb_set`](../../docs/core_catalog/bindings/audio.lm2#L10885) — Записать элемент матрицы по строке и столбцу, выделив память при необходимости.
- [`audio\dsp\smatrixb_size`](../../docs/core_catalog/bindings/audio.lm2#L8477) — Получить число строк и столбцов разреженной матрицы.
- [`audio\dsp\smatrixb_vmul`](../../docs/core_catalog/bindings/audio.lm2#L8638) — Умножить разреженную матрицу на вектор.
- [`audio\dsp\smatrixb_vmulf`](../../docs/core_catalog/bindings/audio.lm2#L8643) — Умножить разреженную двоичную матрицу на вектор с плавающей точкой.
- [`audio\dsp\smatrixf_clear`](../../docs/core_catalog/bindings/audio.lm2#L18854) — Обнулить элементы, сохранив выделенную память.
- [`audio\dsp\smatrixf_create`](../../docs/core_catalog/bindings/audio.lm2#L20640) — Создать нулевую разреженную матрицу `M × N`.
- [`audio\dsp\smatrixf_create_array`](../../docs/core_catalog/bindings/audio.lm2#L11950) — Создать разреженную матрицу `M × N` из массива.
- [`audio\dsp\smatrixf_delete`](../../docs/core_catalog/bindings/audio.lm2#L10700) — Удалить элемент по индексу и освободить его память.
- [`audio\dsp\smatrixf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18859) — Удалить объект и освободить всю внутреннюю память.
- [`audio\dsp\smatrixf_eye`](../../docs/core_catalog/bindings/audio.lm2#L18864) — Сделать матрицу единичной: установить диагональные элементы в `1`, остальные — в `0`.
- [`audio\dsp\smatrixf_get`](../../docs/core_catalog/bindings/audio.lm2#L10705) — Получить элемент матрицы по строке и столбцу.
- [`audio\dsp\smatrixf_insert`](../../docs/core_catalog/bindings/audio.lm2#L10797) — Вставить элемент по индексу, выделив память при необходимости.
- [`audio\dsp\smatrixf_isset`](../../docs/core_catalog/bindings/audio.lm2#L10710) — Проверить, задано ли значение и выделена ли для него память.
- [`audio\dsp\smatrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L19975) — Перемножить разреженные матрицы: `Z = X Y`.
- [`audio\dsp\smatrixf_print`](../../docs/core_catalog/bindings/audio.lm2#L18869) — Вывести разреженную матрицу в компактном виде в `stdout`.
- [`audio\dsp\smatrixf_reset`](../../docs/core_catalog/bindings/audio.lm2#L18879) — Обнулить элементы и освободить память.
- [`audio\dsp\smatrixf_set`](../../docs/core_catalog/bindings/audio.lm2#L10802) — Записать элемент матрицы по строке и столбцу, выделив память при необходимости.
- [`audio\dsp\smatrixf_size`](../../docs/core_catalog/bindings/audio.lm2#L8482) — Получить число строк и столбцов разреженной матрицы.
- [`audio\dsp\smatrixf_vmul`](../../docs/core_catalog/bindings/audio.lm2#L8648) — Умножить разреженную матрицу на вектор.
- [`audio\dsp\smatrixi_clear`](../../docs/core_catalog/bindings/audio.lm2#L18884) — Обнулить элементы, сохранив выделенную память.
- [`audio\dsp\smatrixi_create`](../../docs/core_catalog/bindings/audio.lm2#L20645) — Создать нулевую разреженную матрицу `M × N`.
- [`audio\dsp\smatrixi_create_array`](../../docs/core_catalog/bindings/audio.lm2#L11955) — Создать разреженную матрицу `M × N` из массива.
- [`audio\dsp\smatrixi_delete`](../../docs/core_catalog/bindings/audio.lm2#L10715) — Удалить элемент по индексу и освободить его память.
- [`audio\dsp\smatrixi_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18889) — Удалить объект и освободить всю внутреннюю память.
- [`audio\dsp\smatrixi_eye`](../../docs/core_catalog/bindings/audio.lm2#L18894) — Сделать матрицу единичной: установить диагональные элементы в `1`, остальные — в `0`.
- [`audio\dsp\smatrixi_get`](../../docs/core_catalog/bindings/audio.lm2#L10720) — Получить элемент матрицы по строке и столбцу.
- [`audio\dsp\smatrixi_insert`](../../docs/core_catalog/bindings/audio.lm2#L10861) — Вставить элемент по индексу, выделив память при необходимости.
- [`audio\dsp\smatrixi_isset`](../../docs/core_catalog/bindings/audio.lm2#L10725) — Проверить, задано ли значение и выделена ли для него память.
- [`audio\dsp\smatrixi_mul`](../../docs/core_catalog/bindings/audio.lm2#L19980) — Перемножить разреженные матрицы: `Z = X Y`.
- [`audio\dsp\smatrixi_print`](../../docs/core_catalog/bindings/audio.lm2#L18899) — Вывести разреженную матрицу в компактном виде в `stdout`.
- [`audio\dsp\smatrixi_reset`](../../docs/core_catalog/bindings/audio.lm2#L18909) — Обнулить элементы и освободить память.
- [`audio\dsp\smatrixi_set`](../../docs/core_catalog/bindings/audio.lm2#L10866) — Записать элемент матрицы по строке и столбцу, выделив память при необходимости.
- [`audio\dsp\smatrixi_size`](../../docs/core_catalog/bindings/audio.lm2#L8487) — Получить число строк и столбцов разреженной матрицы.
- [`audio\dsp\smatrixi_vmul`](../../docs/core_catalog/bindings/audio.lm2#L8653) — Умножить разреженную матрицу на вектор.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
