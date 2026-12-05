# Векторные и матричные вычисления

Векторные и матричные вычисления — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_v`, `_x`, `_n` | Два входных вектора длины `_n`; объект `dotprod` хранит коэффициенты `_v` и применяет их к `_x`. |
| `_y` | Место для одного скалярного или комплексного результата произведения. |
| `_select` | Выбор реализации вычисления скалярного произведения. |

- [`audio\dsp\dotprod_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25283) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\dotprod_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25295) — Создать объект скалярного произведения векторов.
- [`audio\dsp\dotprod_cccf_create_rev`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25308) — Создать объект скалярного произведения с обратным порядком коэффициентов.
- [`audio\dsp\dotprod_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25321) — Удалить объект скалярного произведения и освободить всю внутреннюю память.
- [`audio\dsp\dotprod_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25333) — Вычислить скалярное произведение для входного массива.
- [`audio\dsp\dotprod_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25347) — Вывести внутренние данные объекта скалярного произведения в стандартный вывод.
- [`audio\dsp\dotprod_cccf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25359)
- [`audio\dsp\dotprod_cccf_recreate_rev`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25373)
- [`audio\dsp\dotprod_cccf_run`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25387) — Вычислить скалярное произведение без создания объекта.
- [`audio\dsp\dotprod_cccf_run4`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25402)
- [`audio\dsp\dotprod_cccf_runtime_select`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25417) — Выбрать способ выполнения во время работы.
- [`audio\dsp\dotprod_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25430) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\dotprod_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25442) — Создать объект скалярного произведения векторов.
- [`audio\dsp\dotprod_crcf_create_rev`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25455) — Создать объект скалярного произведения с обратным порядком коэффициентов.
- [`audio\dsp\dotprod_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25468) — Удалить объект скалярного произведения и освободить всю внутреннюю память.
- [`audio\dsp\dotprod_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25480) — Вычислить скалярное произведение для входного массива.
- [`audio\dsp\dotprod_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25494) — Вывести внутренние данные объекта скалярного произведения в стандартный вывод.
- [`audio\dsp\dotprod_crcf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25506)
- [`audio\dsp\dotprod_crcf_recreate_rev`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25520)
- [`audio\dsp\dotprod_crcf_run`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25534) — Вычислить скалярное произведение без создания объекта.
- [`audio\dsp\dotprod_crcf_run4`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25549)
- [`audio\dsp\dotprod_crcf_runtime_select`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25564) — Выбрать способ выполнения во время работы.
- [`audio\dsp\dotprod_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25577) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\dotprod_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25589) — Создать объект скалярного произведения векторов.
- [`audio\dsp\dotprod_rrrf_create_rev`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25602) — Создать объект скалярного произведения с обратным порядком коэффициентов.
- [`audio\dsp\dotprod_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25615) — Удалить объект скалярного произведения и освободить всю внутреннюю память.
- [`audio\dsp\dotprod_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25627) — Вычислить скалярное произведение для входного массива.
- [`audio\dsp\dotprod_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25641) — Вывести внутренние данные объекта скалярного произведения в стандартный вывод.
- [`audio\dsp\dotprod_rrrf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25653)
- [`audio\dsp\dotprod_rrrf_recreate_rev`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25667)
- [`audio\dsp\dotprod_rrrf_run`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25681) — Вычислить скалярное произведение без создания объекта.
- [`audio\dsp\dotprod_rrrf_run4`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25696)
- [`audio\dsp\dotprod_rrrf_runtime_select`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25711) — Выбрать способ выполнения во время работы.
- [`audio\dsp\liquid_bdotprod`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36762) — Вычислить двоичное скалярное произведение двух целых чисел.
- [`audio\dsp\liquid_bdotprod_uint16`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36775) — Вычислить двоичные скалярные произведения 16-битных слов.
- [`audio\dsp\liquid_bdotprod_uint32`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36788) — Вычислить двоичные скалярные произведения 32-битных слов.
- [`audio\dsp\liquid_bdotprod_uint8`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36801) — Вычислить двоичные скалярные произведения 8-битных слов.
- [`audio\dsp\liquid_sumsqcf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38697)
- [`audio\dsp\liquid_sumsqf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38710)


<a id="family-dsp-vector"></a>
### Векторные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `_x`, `_y`, `_n` | Входной вектор и второй вектор/выход выбранной операции; `_n` задаёт число компонентов. |
| `_z` | Выходной вектор для бинарных операций, имеющих отдельное назначение. |
| `_c`, `_a`, `_b` | Скалярный множитель, добавка или ограничивающие значения. |
| `_theta` | Угол поворота комплексных отсчётов в радианах. |

- [`audio\dsp\liquid_compare_float`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36901) — Сравнить два значения `float`, например для `qsort`.
- [`audio\dsp\liquid_vectorcf_abs`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38919) — Вычислить модуль каждого элемента: `y[i] = \|x[i]\|`.
- [`audio\dsp\liquid_vectorcf_add`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38933) — Сложить элементы попарно: `z[i] = x[i] + y[i]`.
- [`audio\dsp\liquid_vectorcf_addscalar`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38948) — Прибавить скаляр к каждому элементу: `y[i] = x[i] + c`.
- [`audio\dsp\liquid_vectorcf_carg`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38963) — Вычислить фазу каждого элемента: `theta[i] = arg(x[i])`.
- [`audio\dsp\liquid_vectorcf_cexpj`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38977) — Вычислить комплексное вращение фазы: `x[i] = exp(j theta[i])`.
- [`audio\dsp\liquid_vectorcf_init`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38991) — Заполнить вектор скаляром: `x[i] = c`.
- [`audio\dsp\liquid_vectorcf_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39005) — Перемножить элементы попарно: `z[i] = x[i] * y[i]`.
- [`audio\dsp\liquid_vectorcf_mulscalar`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39020) — Умножить каждый элемент на скаляр: `y[i] = x[i] * c`.
- [`audio\dsp\liquid_vectorcf_norm`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39035) — Вычислить норму l₂: `sqrt(sum(\|x\|²))`.
- [`audio\dsp\liquid_vectorcf_normalize`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39048) — Нормировать вектор по норме l₂: `y[i] = x[i]/norm(x)`.
- [`audio\dsp\liquid_vectorcf_pnorm`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39062) — Вычислить норму lₚ: `sum(\|x\|ᵖ)^(1/p)`.
- [`audio\dsp\liquid_vectorcf_sumsq`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39076) — Вычислить сумму квадратов модулей: `sum(\|x\|²)`.
- [`audio\dsp\liquid_vectorf_abs`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39089) — Вычислить модуль каждого элемента: `y[i] = \|x[i]\|`.
- [`audio\dsp\liquid_vectorf_add`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39103) — Сложить элементы попарно: `z[i] = x[i] + y[i]`.
- [`audio\dsp\liquid_vectorf_addscalar`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39118) — Прибавить скаляр к каждому элементу: `y[i] = x[i] + c`.
- [`audio\dsp\liquid_vectorf_carg`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39133) — Вычислить фазу каждого элемента: `theta[i] = arg(x[i])`.
- [`audio\dsp\liquid_vectorf_cexpj`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39147) — Вычислить комплексное вращение фазы: `x[i] = exp(j theta[i])`.
- [`audio\dsp\liquid_vectorf_init`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39161) — Заполнить вектор скаляром: `x[i] = c`.
- [`audio\dsp\liquid_vectorf_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39175) — Перемножить элементы попарно: `z[i] = x[i] * y[i]`.
- [`audio\dsp\liquid_vectorf_mulscalar`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39190) — Умножить каждый элемент на скаляр: `y[i] = x[i] * c`.
- [`audio\dsp\liquid_vectorf_norm`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39205) — Вычислить норму l₂: `sqrt(sum(\|x\|²))`.
- [`audio\dsp\liquid_vectorf_normalize`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39218) — Нормировать вектор по норме l₂: `y[i] = x[i]/norm(x)`.
- [`audio\dsp\liquid_vectorf_pnorm`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39232) — Вычислить норму lₚ: `sum(\|x\|ᵖ)^(1/p)`.
- [`audio\dsp\liquid_vectorf_sumsq`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39246) — Вычислить сумму квадратов модулей: `sum(\|x\|²)`.


<a id="family-audio-log"></a>
### Диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_level`, `_file`, `_line`, `_format`, `_ap` | Уровень, исходная позиция, формат и подготовленный список аргументов сообщения. |

- [`audio\dsp\liquid_vlog`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39259) — Добавить сообщение с переменным числом аргументов в журнал.


<a id="family-dsp-matrix-real"></a>
### Плотные вещественные матрицы

| Аргументы | Назначение и использование |
| --- | --- |
| `_x`, `_y`, `_z` | Матрицы-операнды и результат `_z`; `trans`, `hermitian` и `inv` преобразуют `_x` на месте. |
| `_r`, `_c`, `_rx`, `_cx`, `_ry`, `_cy`, `_rz`, `_cz` | Размеры «строки × столбцы». Для матричного произведения `_cx = _ry`, результат имеет `_rx × _cy`; `pmul` умножает поэлементно одинаковые формы. |
| `_A`, `_b`, `_n`, `_opts` | Коэффициенты квадратной системы размера `_n`, правая часть и настройки решателя. |
| `_l`, `_u`, `_p` | Выходные нижний/верхний треугольные множители и перестановка для разложения. |

- [`audio\dsp\matrix_add`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39291) — Поэлементно сложить матрицы `X` и `Y`, записав результат в `Z`.
- [`audio\dsp\matrix_aug`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39307) — Объединить матрицы `X` и `Y`, сохранив результат в `Z`.
- [`audio\dsp\matrix_cgsolve`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39327) — Решить систему линейных уравнений методом сопряжённых градиентов.
- [`audio\dsp\matrix_chol`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39343) — Вычислить разложение Cholesky симметричной или эрмитовой положительно определённой матрицы.
- [`audio\dsp\matrix_det`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39357) — Вычислить определитель квадратной матрицы `X`.
- [`audio\dsp\matrix_div`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39371) — Решить `X = Y Z` относительно `Z` для квадратных матриц размера `n`.
- [`audio\dsp\matrix_eye`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39386) — Создать единичную квадратную матрицу размера `n`.
- [`audio\dsp\matrix_gjelim`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39399) — Выполнить исключение Gauss–Jordan для матрицы `X`.
- [`audio\dsp\matrix_gramschmidt`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39413) — Ортонормировать векторы алгоритмом Gram–Schmidt.
- [`audio\dsp\matrix_hermitian`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39428) — Выполнить эрмитово сопряжение матрицы `X` на месте.
- [`audio\dsp\matrix_hermitian_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39442) — Вычислить `Xᴴ X` для матрицы размера `m × n`.
- [`audio\dsp\matrix_inv`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39457) — Вычислить обратную квадратную матрицу `X`.
- [`audio\dsp\matrix_linsolve`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39471) — Решить систему `n` линейных уравнений `A x = b`.
- [`audio\dsp\matrix_ludecomp_crout`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39487) — Выполнить разложение L/U/P методом Crout.
- [`audio\dsp\matrix_ludecomp_doolittle`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39504) — Выполнить разложение L/U/P методом Doolittle.
- [`audio\dsp\matrix_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39521) — Перемножить матрицы `X` и `Y`, записав результат в `Z`.
- [`audio\dsp\matrix_mul_hermitian`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39541) — Вычислить `X Xᴴ` для матрицы размера `m × n`.
- [`audio\dsp\matrix_mul_transpose`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39556) — Вычислить `X Xᵀ` для матрицы размера `m × n`.
- [`audio\dsp\matrix_ones`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39571) — Создать матрицу размера `n`, заполненную единицами.
- [`audio\dsp\matrix_pdiv`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39585) — Поэлементно разделить матрицы: `Z[i,j] = X[i,j] / Y[i,j]`.
- [`audio\dsp\matrix_pivot`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39601) — Выполнить преобразование с опорным элементом `X[i,j]`.
- [`audio\dsp\matrix_pmul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39617) — Поэлементно перемножить матрицы: `Z[i,j] = X[i,j] * Y[i,j]`.
- [`audio\dsp\matrix_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39633) — Вывести массив как матрицу в `stdout`.
- [`audio\dsp\matrix_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39647) — Выполнить QR-разложение алгоритмом Gram–Schmidt: `A = Q R`.
- [`audio\dsp\matrix_sub`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39663) — Поэлементно вычесть матрицы: `Z[i,j] = X[i,j] - Y[i,j]`.
- [`audio\dsp\matrix_swaprows`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39679) — Поменять местами строки `_r1` и `_r2` матрицы `X`.
- [`audio\dsp\matrix_trans`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39695) — Транспонировать матрицу `X` на месте.
- [`audio\dsp\matrix_transpose_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39709) — Вычислить `Xᵀ X` для матрицы размера `m × n`.
- [`audio\dsp\matrix_zeros`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39724) — Создать нулевую матрицу размера `n`.
- [`audio\dsp\matrixc_add`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39738) — Поэлементно сложить матрицы `X` и `Y`, записав результат в `Z`.
- [`audio\dsp\matrixc_aug`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39754) — Объединить матрицы `X` и `Y`, сохранив результат в `Z`.
- [`audio\dsp\matrixc_cgsolve`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39774) — Решить систему линейных уравнений методом сопряжённых градиентов.
- [`audio\dsp\matrixc_chol`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39790) — Вычислить разложение Cholesky симметричной или эрмитовой положительно определённой матрицы.
- [`audio\dsp\matrixc_det`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39804) — Вычислить определитель квадратной матрицы `X`.
- [`audio\dsp\matrixc_div`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39818) — Решить `X = Y Z` относительно `Z` для квадратных матриц размера `n`.
- [`audio\dsp\matrixc_eye`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39833) — Создать единичную квадратную матрицу размера `n`.
- [`audio\dsp\matrixc_gjelim`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39846) — Выполнить исключение Gauss–Jordan для матрицы `X`.
- [`audio\dsp\matrixc_gramschmidt`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39860) — Ортонормировать векторы алгоритмом Gram–Schmidt.
- [`audio\dsp\matrixc_hermitian`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39875) — Выполнить эрмитово сопряжение матрицы `X` на месте.
- [`audio\dsp\matrixc_hermitian_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39889) — Вычислить `Xᴴ X` для матрицы размера `m × n`.
- [`audio\dsp\matrixc_inv`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39904) — Вычислить обратную квадратную матрицу `X`.
- [`audio\dsp\matrixc_linsolve`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39918) — Решить систему `n` линейных уравнений `A x = b`.
- [`audio\dsp\matrixc_ludecomp_crout`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39934) — Выполнить разложение L/U/P методом Crout.
- [`audio\dsp\matrixc_ludecomp_doolittle`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39951) — Выполнить разложение L/U/P методом Doolittle.
- [`audio\dsp\matrixc_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39968) — Перемножить матрицы `X` и `Y`, записав результат в `Z`.
- [`audio\dsp\matrixc_mul_hermitian`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39988) — Вычислить `X Xᴴ` для матрицы размера `m × n`.
- [`audio\dsp\matrixc_mul_transpose`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40003) — Вычислить `X Xᵀ` для матрицы размера `m × n`.
- [`audio\dsp\matrixc_ones`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40018) — Создать матрицу размера `n`, заполненную единицами.
- [`audio\dsp\matrixc_pdiv`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40032) — Поэлементно разделить матрицы: `Z[i,j] = X[i,j] / Y[i,j]`.
- [`audio\dsp\matrixc_pivot`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40048) — Выполнить преобразование с опорным элементом `X[i,j]`.
- [`audio\dsp\matrixc_pmul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40064) — Поэлементно перемножить матрицы: `Z[i,j] = X[i,j] * Y[i,j]`.
- [`audio\dsp\matrixc_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40080) — Вывести массив как матрицу в `stdout`.
- [`audio\dsp\matrixc_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40094) — Выполнить QR-разложение алгоритмом Gram–Schmidt: `A = Q R`.
- [`audio\dsp\matrixc_sub`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40110) — Поэлементно вычесть матрицы: `Z[i,j] = X[i,j] - Y[i,j]`.
- [`audio\dsp\matrixc_swaprows`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40126) — Поменять местами строки `_r1` и `_r2` матрицы `X`.
- [`audio\dsp\matrixc_trans`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40142) — Транспонировать матрицу `X` на месте.
- [`audio\dsp\matrixc_transpose_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40156) — Вычислить `Xᵀ X` для матрицы размера `m × n`.
- [`audio\dsp\matrixc_zeros`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40171) — Создать нулевую матрицу размера `n`.
- [`audio\dsp\matrixf_add`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40632) — Поэлементно сложить матрицы `X` и `Y`, записав результат в `Z`.
- [`audio\dsp\matrixf_aug`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40648) — Объединить матрицы `X` и `Y`, сохранив результат в `Z`.
- [`audio\dsp\matrixf_cgsolve`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40668) — Решить систему линейных уравнений методом сопряжённых градиентов.
- [`audio\dsp\matrixf_chol`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40684) — Вычислить разложение Cholesky симметричной или эрмитовой положительно определённой матрицы.
- [`audio\dsp\matrixf_det`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40698) — Вычислить определитель квадратной матрицы `X`.
- [`audio\dsp\matrixf_div`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40712) — Решить `X = Y Z` относительно `Z` для квадратных матриц размера `n`.
- [`audio\dsp\matrixf_eye`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40727) — Создать единичную квадратную матрицу размера `n`.
- [`audio\dsp\matrixf_gjelim`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40740) — Выполнить исключение Gauss–Jordan для матрицы `X`.
- [`audio\dsp\matrixf_gramschmidt`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40754) — Ортонормировать векторы алгоритмом Gram–Schmidt.
- [`audio\dsp\matrixf_hermitian`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40769) — Выполнить эрмитово сопряжение матрицы `X` на месте.
- [`audio\dsp\matrixf_hermitian_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40783) — Вычислить `Xᴴ X` для матрицы размера `m × n`.
- [`audio\dsp\matrixf_inv`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40798) — Вычислить обратную квадратную матрицу `X`.
- [`audio\dsp\matrixf_linsolve`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40812) — Решить систему `n` линейных уравнений `A x = b`.
- [`audio\dsp\matrixf_ludecomp_crout`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40828) — Выполнить разложение L/U/P методом Crout.
- [`audio\dsp\matrixf_ludecomp_doolittle`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40845) — Выполнить разложение L/U/P методом Doolittle.
- [`audio\dsp\matrixf_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40862) — Перемножить матрицы `X` и `Y`, записав результат в `Z`.
- [`audio\dsp\matrixf_mul_hermitian`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40882) — Вычислить `X Xᴴ` для матрицы размера `m × n`.
- [`audio\dsp\matrixf_mul_transpose`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40897) — Вычислить `X Xᵀ` для матрицы размера `m × n`.
- [`audio\dsp\matrixf_ones`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40912) — Создать матрицу размера `n`, заполненную единицами.
- [`audio\dsp\matrixf_pdiv`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40926) — Поэлементно разделить матрицы: `Z[i,j] = X[i,j] / Y[i,j]`.
- [`audio\dsp\matrixf_pivot`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40942) — Выполнить преобразование с опорным элементом `X[i,j]`.
- [`audio\dsp\matrixf_pmul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40958) — Поэлементно перемножить матрицы: `Z[i,j] = X[i,j] * Y[i,j]`.
- [`audio\dsp\matrixf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40974) — Вывести массив как матрицу в `stdout`.
- [`audio\dsp\matrixf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40988) — Выполнить QR-разложение алгоритмом Gram–Schmidt: `A = Q R`.
- [`audio\dsp\matrixf_sub`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41004) — Поэлементно вычесть матрицы: `Z[i,j] = X[i,j] - Y[i,j]`.
- [`audio\dsp\matrixf_swaprows`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41020) — Поменять местами строки `_r1` и `_r2` матрицы `X`.
- [`audio\dsp\matrixf_trans`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41036) — Транспонировать матрицу `X` на месте.
- [`audio\dsp\matrixf_transpose_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41050) — Вычислить `Xᵀ X` для матрицы размера `m × n`.
- [`audio\dsp\matrixf_zeros`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41065) — Создать нулевую матрицу размера `n`.


<a id="family-dsp-matrix-complex"></a>
### Плотные комплексные матрицы

| Аргументы | Назначение и использование |
| --- | --- |
| `_x`, `_y`, `_z` | Матрицы-операнды и результат `_z`; `trans`, `hermitian` и `inv` преобразуют `_x` на месте. |
| `_r`, `_c`, `_rx`, `_cx`, `_ry`, `_cy`, `_rz`, `_cz` | Размеры «строки × столбцы». Для матричного произведения `_cx = _ry`, результат имеет `_rx × _cy`; `pmul` умножает поэлементно одинаковые формы. |
| `_A`, `_b`, `_n`, `_opts` | Коэффициенты квадратной системы размера `_n`, правая часть и настройки решателя. |
| `_l`, `_u`, `_p` | Выходные нижний/верхний треугольные множители и перестановка для разложения. |

- [`audio\dsp\matrixcf_add`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40185) — Поэлементно сложить матрицы `X` и `Y`, записав результат в `Z`.
- [`audio\dsp\matrixcf_aug`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40201) — Объединить матрицы `X` и `Y`, сохранив результат в `Z`.
- [`audio\dsp\matrixcf_cgsolve`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40221) — Решить систему линейных уравнений методом сопряжённых градиентов.
- [`audio\dsp\matrixcf_chol`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40237) — Вычислить разложение Cholesky симметричной или эрмитовой положительно определённой матрицы.
- [`audio\dsp\matrixcf_det`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40251) — Вычислить определитель квадратной матрицы `X`.
- [`audio\dsp\matrixcf_div`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40265) — Решить `X = Y Z` относительно `Z` для квадратных матриц размера `n`.
- [`audio\dsp\matrixcf_eye`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40280) — Создать единичную квадратную матрицу размера `n`.
- [`audio\dsp\matrixcf_gjelim`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40293) — Выполнить исключение Gauss–Jordan для матрицы `X`.
- [`audio\dsp\matrixcf_gramschmidt`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40307) — Ортонормировать векторы алгоритмом Gram–Schmidt.
- [`audio\dsp\matrixcf_hermitian`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40322) — Выполнить эрмитово сопряжение матрицы `X` на месте.
- [`audio\dsp\matrixcf_hermitian_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40336) — Вычислить `Xᴴ X` для матрицы размера `m × n`.
- [`audio\dsp\matrixcf_inv`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40351) — Вычислить обратную квадратную матрицу `X`.
- [`audio\dsp\matrixcf_linsolve`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40365) — Решить систему `n` линейных уравнений `A x = b`.
- [`audio\dsp\matrixcf_ludecomp_crout`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40381) — Выполнить разложение L/U/P методом Crout.
- [`audio\dsp\matrixcf_ludecomp_doolittle`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40398) — Выполнить разложение L/U/P методом Doolittle.
- [`audio\dsp\matrixcf_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40415) — Перемножить матрицы `X` и `Y`, записав результат в `Z`.
- [`audio\dsp\matrixcf_mul_hermitian`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40435) — Вычислить `X Xᴴ` для матрицы размера `m × n`.
- [`audio\dsp\matrixcf_mul_transpose`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40450) — Вычислить `X Xᵀ` для матрицы размера `m × n`.
- [`audio\dsp\matrixcf_ones`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40465) — Создать матрицу размера `n`, заполненную единицами.
- [`audio\dsp\matrixcf_pdiv`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40479) — Поэлементно разделить матрицы: `Z[i,j] = X[i,j] / Y[i,j]`.
- [`audio\dsp\matrixcf_pivot`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40495) — Выполнить преобразование с опорным элементом `X[i,j]`.
- [`audio\dsp\matrixcf_pmul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40511) — Поэлементно перемножить матрицы: `Z[i,j] = X[i,j] * Y[i,j]`.
- [`audio\dsp\matrixcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40527) — Вывести массив как матрицу в `stdout`.
- [`audio\dsp\matrixcf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40541) — Выполнить QR-разложение алгоритмом Gram–Schmidt: `A = Q R`.
- [`audio\dsp\matrixcf_sub`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40557) — Поэлементно вычесть матрицы: `Z[i,j] = X[i,j] - Y[i,j]`.
- [`audio\dsp\matrixcf_swaprows`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40573) — Поменять местами строки `_r1` и `_r2` матрицы `X`.
- [`audio\dsp\matrixcf_trans`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40589) — Транспонировать матрицу `X` на месте.
- [`audio\dsp\matrixcf_transpose_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40603) — Вычислить `Xᵀ X` для матрицы размера `m × n`.
- [`audio\dsp\matrixcf_zeros`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40618) — Создать нулевую матрицу размера `n`.


<a id="family-dsp-polynomial"></a>
### Полиномы

| Аргументы | Назначение и использование |
| --- | --- |
| `_p`, `_poly`, `_k` | Коэффициенты по возрастанию степени; `_k` — их число, степень равна `_k−1`. При fit сюда записывается результат. |
| `_x`, `_y`, `_n`, `_x0` | Для fit/interpolation — `_n` точек и их значений; `_x0` — точка вычисления. Для `val` `_x` — одно значение аргумента. |
| `_w`, `_roots` | Барицентрические веса либо выходной массив `_k−1` корней. |
| `_a`, `_b`, `_c`, `_order_a`, `_order_b` | Множимые полиномы с указанными порядками и массив коэффициентов результата. |

- [`audio\dsp\poly_findroots`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44212) — Найти комплексные корни полинома.
- [`audio\dsp\poly_findroots_bairstow`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44226) — Найти комплексные корни полинома методом Bairstow.
- [`audio\dsp\poly_fit`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44254) — Подобрать полином по данным методом наименьших квадратов.
- [`audio\dsp\poly_fit_lagrange`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44270) — Построить точный интерполяционный полином Lagrange по набору данных.
- [`audio\dsp\poly_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44285) — Построить интерполяционный полином Lagrange в барицентрической форме.
- [`audio\dsp\poly_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44314) — Перемножить полиномы `a` и `b`; длина массива коэффициентов результата равна `length(a) + length(b) - 1`.
- [`audio\dsp\poly_val`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44330) — Вычислить полином `_p` в точке `_x`.
- [`audio\dsp\poly_val_lagrange_barycentric`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44344) — Выполнить интерполяцию Lagrange с барицентрическими весами.
- [`audio\dsp\polyc_findroots`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44416) — Найти комплексные корни полинома.
- [`audio\dsp\polyc_findroots_bairstow`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44430) — Найти комплексные корни полинома методом Bairstow.
- [`audio\dsp\polyc_fit`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44458) — Подобрать полином по данным методом наименьших квадратов.
- [`audio\dsp\polyc_fit_lagrange`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44474) — Построить точный интерполяционный полином Lagrange по набору данных.
- [`audio\dsp\polyc_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44489) — Построить интерполяционный полином Lagrange в барицентрической форме.
- [`audio\dsp\polyc_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44518) — Перемножить полиномы `a` и `b`; длина массива коэффициентов результата равна `length(a) + length(b) - 1`.
- [`audio\dsp\polyc_val`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44534) — Вычислить полином `_p` в точке `_x`.
- [`audio\dsp\polyc_val_lagrange_barycentric`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44548) — Выполнить интерполяцию Lagrange с барицентрическими весами.
- [`audio\dsp\polycf_findroots`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44620) — Найти комплексные корни полинома.
- [`audio\dsp\polycf_findroots_bairstow`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44634) — Найти комплексные корни полинома методом Bairstow.
- [`audio\dsp\polycf_fit`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44662) — Подобрать полином по данным методом наименьших квадратов.
- [`audio\dsp\polycf_fit_lagrange`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44678) — Построить точный интерполяционный полином Lagrange по набору данных.
- [`audio\dsp\polycf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44693) — Построить интерполяционный полином Lagrange в барицентрической форме.
- [`audio\dsp\polycf_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44722) — Перемножить полиномы `a` и `b`; длина массива коэффициентов результата равна `length(a) + length(b) - 1`.
- [`audio\dsp\polycf_val`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44738) — Вычислить полином `_p` в точке `_x`.
- [`audio\dsp\polycf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44752) — Выполнить интерполяцию Lagrange с барицентрическими весами.
- [`audio\dsp\polyf_findroots`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44824) — Найти комплексные корни полинома.
- [`audio\dsp\polyf_findroots_bairstow`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44838) — Найти комплексные корни полинома методом Bairstow.
- [`audio\dsp\polyf_fit`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44866) — Подобрать полином по данным методом наименьших квадратов.
- [`audio\dsp\polyf_fit_lagrange`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44882) — Построить точный интерполяционный полином Lagrange по набору данных.
- [`audio\dsp\polyf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44897) — Построить интерполяционный полином Lagrange в барицентрической форме.
- [`audio\dsp\polyf_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44926) — Перемножить полиномы `a` и `b`; длина массива коэффициентов результата равна `length(a) + length(b) - 1`.
- [`audio\dsp\polyf_val`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44942) — Вычислить полином `_p` в точке `_x`.
- [`audio\dsp\polyf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44956) — Выполнить интерполяцию Lagrange с барицентрическими весами.


<a id="family-dsp-smatrix"></a>
### Разреженные матрицы

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_m`, `_n`, `_mx`, `_nx`, `_my`, `_ny` | Числа строк и столбцов; в операциях доступа `_m`, `_n` задают индексы строки и столбца. |
| `_v` | Значение записываемого элемента разреженной матрицы. |
| `_x`, `_y`, `_z`, `_A` | Матрицы или векторы выбранной операции: `_z` — результат бинарных матричных операций, `_y` — выход произведения с вектором. |

- [`audio\dsp\smatrixb_clear`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48941) — Обнулить элементы, сохранив выделенную память.
- [`audio\dsp\smatrixb_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48953) — Создать нулевую разреженную матрицу `M × N`.
- [`audio\dsp\smatrixb_create_array`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48966) — Создать разреженную матрицу `M × N` из массива.
- [`audio\dsp\smatrixb_delete`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48980) — Удалить элемент по индексу и освободить его память.
- [`audio\dsp\smatrixb_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48994) — Удалить объект и освободить всю внутреннюю память.
- [`audio\dsp\smatrixb_eye`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49006) — Сделать матрицу единичной: установить диагональные элементы в `1`, остальные — в `0`.
- [`audio\dsp\smatrixb_get`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49018) — Получить элемент матрицы по строке и столбцу.
- [`audio\dsp\smatrixb_insert`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49032) — Вставить элемент по индексу, выделив память при необходимости.
- [`audio\dsp\smatrixb_isset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49047) — Проверить, задано ли значение и выделена ли для него память.
- [`audio\dsp\smatrixb_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49061) — Перемножить разреженные матрицы: `Z = X Y`.
- [`audio\dsp\smatrixb_mulf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49075) — Умножить разреженную двоичную матрицу на матрицу с плавающей точкой.
- [`audio\dsp\smatrixb_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49093) — Вывести разреженную матрицу в компактном виде в `stdout`.
- [`audio\dsp\smatrixb_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49117) — Обнулить элементы и освободить память.
- [`audio\dsp\smatrixb_set`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49129) — Записать элемент матрицы по строке и столбцу, выделив память при необходимости.
- [`audio\dsp\smatrixb_size`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49144) — Получить число строк и столбцов разреженной матрицы.
- [`audio\dsp\smatrixb_vmul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49158) — Умножить разреженную матрицу на вектор.
- [`audio\dsp\smatrixb_vmulf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49172) — Умножить разреженную двоичную матрицу на вектор с плавающей точкой.
- [`audio\dsp\smatrixf_clear`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49186) — Обнулить элементы, сохранив выделенную память.
- [`audio\dsp\smatrixf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49198) — Создать нулевую разреженную матрицу `M × N`.
- [`audio\dsp\smatrixf_create_array`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49211) — Создать разреженную матрицу `M × N` из массива.
- [`audio\dsp\smatrixf_delete`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49225) — Удалить элемент по индексу и освободить его память.
- [`audio\dsp\smatrixf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49239) — Удалить объект и освободить всю внутреннюю память.
- [`audio\dsp\smatrixf_eye`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49251) — Сделать матрицу единичной: установить диагональные элементы в `1`, остальные — в `0`.
- [`audio\dsp\smatrixf_get`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49263) — Получить элемент матрицы по строке и столбцу.
- [`audio\dsp\smatrixf_insert`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49277) — Вставить элемент по индексу, выделив память при необходимости.
- [`audio\dsp\smatrixf_isset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49292) — Проверить, задано ли значение и выделена ли для него память.
- [`audio\dsp\smatrixf_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49306) — Перемножить разреженные матрицы: `Z = X Y`.
- [`audio\dsp\smatrixf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49320) — Вывести разреженную матрицу в компактном виде в `stdout`.
- [`audio\dsp\smatrixf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49344) — Обнулить элементы и освободить память.
- [`audio\dsp\smatrixf_set`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49356) — Записать элемент матрицы по строке и столбцу, выделив память при необходимости.
- [`audio\dsp\smatrixf_size`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49371) — Получить число строк и столбцов разреженной матрицы.
- [`audio\dsp\smatrixf_vmul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49385) — Умножить разреженную матрицу на вектор.
- [`audio\dsp\smatrixi_clear`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49399) — Обнулить элементы, сохранив выделенную память.
- [`audio\dsp\smatrixi_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49411) — Создать нулевую разреженную матрицу `M × N`.
- [`audio\dsp\smatrixi_create_array`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49424) — Создать разреженную матрицу `M × N` из массива.
- [`audio\dsp\smatrixi_delete`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49438) — Удалить элемент по индексу и освободить его память.
- [`audio\dsp\smatrixi_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49452) — Удалить объект и освободить всю внутреннюю память.
- [`audio\dsp\smatrixi_eye`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49464) — Сделать матрицу единичной: установить диагональные элементы в `1`, остальные — в `0`.
- [`audio\dsp\smatrixi_get`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49476) — Получить элемент матрицы по строке и столбцу.
- [`audio\dsp\smatrixi_insert`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49490) — Вставить элемент по индексу, выделив память при необходимости.
- [`audio\dsp\smatrixi_isset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49505) — Проверить, задано ли значение и выделена ли для него память.
- [`audio\dsp\smatrixi_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49519) — Перемножить разреженные матрицы: `Z = X Y`.
- [`audio\dsp\smatrixi_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49533) — Вывести разреженную матрицу в компактном виде в `stdout`.
- [`audio\dsp\smatrixi_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49557) — Обнулить элементы и освободить память.
- [`audio\dsp\smatrixi_set`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49569) — Записать элемент матрицы по строке и столбцу, выделив память при необходимости.
- [`audio\dsp\smatrixi_size`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49584) — Получить число строк и столбцов разреженной матрицы.
- [`audio\dsp\smatrixi_vmul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49598) — Умножить разреженную матрицу на вектор.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
